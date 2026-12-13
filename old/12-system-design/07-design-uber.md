# Design Uber

---

## Learning Objectives

- Design a ride-hailing system with real-time driver matching, location tracking, and fare calculation
- Understand geospatial indexing (geohash, quadtree) and why global map scans fail
- Model trip state machines with idempotent transitions
- Design live location updates using Kafka and Redis
- Handle surge pricing, fare estimation, and trip lifecycle
- Estimate capacity for a Uber-scale system

---

## Functional Requirements

```
1. Rider requests a ride (pickup location, destination)
2. System finds nearby available drivers
3. Driver accepts or declines the ride request
4. Real-time location tracking during trip
5. Fare estimate before trip, actual fare after trip
6. Trip lifecycle: requested -> accepted -> en_route -> in_transit -> completed
7. Rider and driver rating system (1-5 stars)
8. Trip history for both riders and drivers
```

## Non-Functional Requirements

```
1. Low latency matching: find driver in < 5 seconds
2. Location updates: driver coords pushed every 4 seconds
3. 99.99% availability (rideshare is critical infrastructure)
4. Consistency: trip state must be strongly consistent
5. Support 20M daily active users, 5M concurrent drivers
6. Accurate fare calculation (surge pricing, tolls, time-based)
```

---

## Capacity Estimation

### Daily volume

```
DAU (riders):              20,000,000
Trips per rider/day:       2
Total trips/day:           40,000,000
Avg trip duration:         20 minutes
Concurrent trips (peak):   40M * 20min / 1440min = ~555,000
```

### Location updates

```
Active drivers:            5,000,000 (peak)
Update frequency:          every 4 seconds
Location updates/sec:      5M / 4 = 1,250,000 updates/sec
Payload per update:        64 bytes (lat, lng, driver_id, timestamp)
Bandwidth:                 1.25M * 64 = 80 MB/s inbound
Storage/day:               1.25M * 64 * 86400 = ~6.9 TB/day (ephemeral, can expire)
```

### Trip data

```
Trips/day:                 40M
Avg trip data:             2 KB (metadata, route points)
Storage/day:               40M * 2 KB = 80 GB/day
Storage/year:              ~29 TB/year
```

### Matching requests

```
Peak matching requests:    40M trips / 1440 min * 3x peak = ~83,000/sec
Each match query:          scan nearby drivers (~100 geohash cells)
Matching service QPS:      ~83,000/sec
```

---

## API Design

### REST APIs

```
POST   /api/v1/trips                     (request ride)
GET    /api/v1/trips/{tripId}            (trip details)
POST   /api/v1/trips/{tripId}/accept     (driver accepts)
POST   /api/v1/trips/{tripId}/start      (trip starts)
POST   /api/v1/trips/{tripId}/complete   (trip completes)
POST   /api/v1/trips/{tripId}/cancel     (cancel trip)
GET    /api/v1/trips/{tripId}/route      (live route)

POST   /api/v1/drivers/location          (update driver location)
GET    /api/v1/drivers/nearby            (find nearby drivers)
PUT    /api/v1/drivers/availability      (go online/offline)

POST   /api/v1/fare/estimate             (fare estimate)
GET    /api/v1/trips/history             (trip history)
POST   /api/v1/trips/{tripId}/rate       (rate trip)
```

### WebSocket frames (driver location stream)

```json
// Driver sends location
{
  "type": "location_update",
  "driver_id": "d_abc",
  "lat": 37.7749,
  "lng": -122.4194,
  "speed": 25.5,
  "heading": 180,
  "timestamp": 1694000000
}

// Server pushes trip update to rider
{
  "type": "trip_update",
  "trip_id": "t_xyz",
  "driver_lat": 37.7750,
  "driver_lng": -122.4195,
  "eta_seconds": 340,
  "status": "en_route"
}
```

---

## Geospatial Indexing

### Why you need a location index

```
Problem: Find all available drivers within 5km of a pickup point.

Naive approach: Scan all 5M drivers, compute distance, filter.
  -> 5M distance calculations per request
  -> 83K requests/sec * 5M = 415 trillion operations/sec
  -> IMPOSSIBLE

Solution: Geospatial index (pre-partition drivers by location)
```

### Grid-based index

```
Divide world into fixed grid cells (e.g., 1km x 1km):
- Each cell has an ID: (lat_grid, lng_grid)
- Drivers stored in a hash map: cell_id -> [driver_ids]
- To find nearby drivers: check the target cell + 8 neighbors

Problem: Grid cells near equator are ~111km wide, near poles they're
much narrower. Fixed grids waste space at high latitudes.
```

### Geohash (recommended)

```
Geohash encodes lat/lng into a string prefix:
- 6 chars precision = ~1.2km x 0.6km cell
- 5 chars precision = ~5km x 5km cell
- Neighboring cells share common prefixes

Example:
  San Francisco: 9q8yy9
  Nearby point:  9q8yy8 (shares "9q8yy" prefix)

Finding nearby drivers:
1. Compute geohash of pickup point (precision 5)
2. Get all 8 neighboring geohash cells
3. Query Redis: SINTERSTORE nearby_drivers geohash:9q8yy9 geohash:9q8yy8 ...
4. Filter by availability and distance

Redis implementation:
  SADD geohash:9q8yy9 driver_1 driver_2 driver_3
  SADD geohash:9q8yy8 driver_4 driver_5
  ...
```

### Geohash neighbor computation (Python)

```python
BASE32 = '0123456789bcdefghjkmnpqrstuvwxyz'

def geohash_encode(lat, lng, precision=6):
    lat_range, lng_range = (-90.0, 90.0), (-180.0, 180.0)
    geohash, bits, ch = [], [16, 8, 4, 2, 1], 0
    even = True
    while len(geohash) < precision:
        for bit in bits:
            if even:
                mid = (lng_range[0] + lng_range[1]) / 2
                if lng >= mid:
                    ch |= bit
                    lng_range = (mid, lng_range[1])
                else:
                    lng_range = (lng_range[0], mid)
            else:
                mid = (lat_range[0] + lat_range[1]) / 2
                if lat >= mid:
                    ch |= bit
                    lat_range = (mid, lat_range[1])
                else:
                    lat_range = (lat_range[0], mid)
            even = not even
        geohash.append(BASE32[ch])
        ch = 0
    return ''.join(geohash)

def geohash_neighbors(geohash):
    """Return the 8 neighboring geohash cells."""
    neighbors = []
    prefix = geohash[:-1]
    last_char = geohash[-1]
    idx = BASE32.index(last_char)
    # 8 directional offsets: N, NE, E, SE, S, SW, W, NW
    offsets = [(-1, 0), (-1, 1), (0, 1), (1, 1),
               (1, 0), (1, -1), (0, -1), (-1, -1)]
    for dr, dc in offsets:
        neighbor_idx = idx + dr * 8 + dc
        if 0 <= neighbor_idx < 32:
            neighbors.append(prefix + BASE32[neighbor_idx])
    return neighbors
```

---

## Live Driver Location Updates

```
Architecture:

Driver App
    |
    | (every 4 seconds)
    v
Load Balancer
    |
    v
Location Service (stateless, horizontally scaled)
    |
    ├──▶ Redis (update driver position: GEOADD drivers_loc lng lat driver_id)
    |
    └──▶ Kafka (location_updates topic for durability and replay)
              |
              v
         Consumer: update analytics, trip tracking
```

### Redis GEOADD for proximity queries

```python
import redis

r = redis.Redis()

# Driver sends location update
def update_driver_location(driver_id, lat, lng):
    r.geoadd("drivers_loc", (lng, lat, driver_id))
    r.expire("drivers_loc", 300)  # auto-cleanup stale entries

# Find nearby available drivers
def find_nearby_drivers(lat, lng, radius_km=5):
    results = r.geosearch(
        "drivers_loc",
        longitude=lng,
        latitude=lat,
        radius=radius_km,
        unit="km",
        withcoord=True,
        sort="ASC"  # nearest first
    )
    return results  # [(driver_id, (lng, lat)), ...]
```

### Why not poll the whole map

```
Wrong approach:
  - Matching service scans ALL driver locations globally
  - 5M drivers * distance calculations = too slow

Correct approach:
  - Redis GEOADD stores drivers in a sorted skip-list by geohash
  - GEORADIUS/GEosearch finds nearby drivers in O(log N + M)
  - N = total drivers, M = results returned
  - Sub-millisecond query time
  - Only check availability flag (Redis hash: driver:{id}:available)
```

---

## Ride Matching Algorithm

```mermaid
flowchart TD
    A[Rider requests ride] --> B[Compute pickup geohash]
    B --> C[Find nearby drivers via GEORADIUS]
    C --> D[Filter: available = true]
    D --> E[Filter: not already on trip]
    E --> F[Score drivers by: distance, rating, eta]
    F --> G[Sort by score, pick top 3]
    G --> H[Send ride request to nearest driver]
    H --> I{Driver accepts within 15s?}
    I -->|Yes| J[Match confirmed, notify rider]
    I -->|No| K[Expiry, try next driver]
    K --> L{More drivers in queue?}
    L -->|Yes| H
    L -->|No| M[No drivers available, show surge/wait]
```

### Driver scoring

```python
import math

def score_driver(driver, pickup_lat, pickup_lng):
    # Distance score (closer = better, max 5km relevance)
    dist = haversine(pickup_lat, pickup_lng,
                     driver['lat'], driver['lng'])
    distance_score = max(0, 1.0 - dist / 5.0)

    # Rating score (normalize 1-5 to 0-1)
    rating_score = (driver['rating'] - 1.0) / 4.0

    # Acceptance rate (higher = better)
    acceptance_score = driver['acceptance_rate']

    # Weighted combination
    score = (0.50 * distance_score +
             0.25 * rating_score +
             0.25 * acceptance_score)

    return score

def haversine(lat1, lng1, lat2, lng2):
    R = 6371  # Earth radius in km
    dlat = math.radians(lat2 - lat1)
    dlng = math.radians(lng2 - lng1)
    a = (math.sin(dlat/2)**2 +
         math.cos(math.radians(lat1)) *
         math.cos(math.radians(lat2)) *
         math.sin(dlng/2)**2)
    return R * 2 * math.asin(math.sqrt(a))
```

### Dispatch with expiry

```
1. Match service selects top 3 drivers by score
2. Sends ride request to driver 1 (nearest)
3. Starts 15-second countdown timer
4. If driver 1 accepts: match confirmed
5. If driver 1 declines or times out: send to driver 2
6. If all 3 decline/timeout: expand search radius, retry
7. If no drivers in expanded radius: inform rider of surge or wait
```

---

## Trip State Machine

```mermaid
stateDiagram-v2
    [*] --> Requested: Rider requests ride
    Requested --> Accepted: Driver accepts
    Requested --> Cancelled_by_rider: Rider cancels
    Accepted --> En_route: Driver heading to pickup
    En_route --> Started: Driver arrives, trip begins
    En_route --> Cancelled_by_driver: Driver cancels
    Started --> Completed: Trip ends
    Completed --> Rated: Rider rates driver
    Rated --> [*]
    Cancelled_by_rider --> [*]
    Cancelled_by_driver --> Requested: Re-match
```

### State transition rules

```
requested -> accepted:
  - Only by assigned driver
  - Must happen within dispatch window

accepted -> en_route:
  - Driver confirms heading to pickup
  - ETA updates sent to rider every 10s

en_route -> started:
  - Driver taps "start trip" at pickup location
  - System verifies pickup location match (within 200m)

started -> completed:
  - Driver taps "end trip" at destination
  - Fare calculated: base + distance + time + surge + tolls

Any state -> cancelled:
  - Rider can cancel before "started" (fee may apply)
  - Driver can cancel before "started" (penalty)
  - After "started": no cancellation, must complete trip
```

### Idempotent state updates

```python
class TripService:
    def transition_trip(self, trip_id, new_state, actor_id):
        # Atomic compare-and-swap to prevent race conditions
        current = db.query(
            "SELECT state, version FROM trips WHERE trip_id = %s",
            trip_id
        )

        if not is_valid_transition(current.state, new_state):
            raise InvalidTransitionError(current.state, new_state)

        # Idempotency: if already in target state, return success
        if current.state == new_state:
            return TripResult(already=True)

        rows_affected = db.execute(
            "UPDATE trips SET state = %s, version = version + 1 "
            "WHERE trip_id = %s AND version = %s",
            new_state, trip_id, current.version
        )

        if rows_affected == 0:
            raise ConcurrentModificationError()

        return TripResult(success=True)
```

---

## Fare Calculation

### Pre-trip estimate

```python
def estimate_fare(pickup, destination, vehicle_type, surge_multiplier):
    distance_km = haversine(pickup.lat, pickup.lng,
                           destination.lat, destination.lng)
    estimated_minutes = distance_km / avg_speed(vehicle_type)

    base_fare = VEHICLE_CONFIGS[vehicle_type]['base']
    per_km = VEHICLE_CONFIGS[vehicle_type]['per_km']
    per_min = VEHICLE_CONFIGS[vehicle_type]['per_min']

    subtotal = base_fare + (distance_km * per_km) + (estimated_minutes * per_min)
    total = subtotal * surge_multiplier
    total += estimate_tolls(pickup, destination)

    return FareEstimate(
        base=base_fare,
        distance_charge=distance_km * per_km,
        time_charge=estimated_minutes * per_min,
        surge=surge_multiplier,
        tolls=estimate_tolls(pickup, destination),
        total=total
    )
```

### Surge pricing

```
Surge = f(demand, supply) in a geographic area

Algorithm:
1. Divide city into grid cells (~1km x 1km)
2. Every 2 minutes, compute for each cell:
   - demand = number of ride requests in last 5 min
   - supply = number of available drivers in cell
   - ratio = demand / max(supply, 1)
3. If ratio > 1.5: surge = min(1.0 + (ratio - 1.5) * 0.5, 3.0)
4. Surge zones shown as heat map on rider's app
5. Surge applied to new requests only (not in-progress trips)

Storage:
  Redis hash: surge:{cell_id} = multiplier (TTL 300s)
  Updated by surge-calculation worker every 2 min
```

---

## Trip Lifecycle Data Model

```sql
CREATE TABLE trips (
    trip_id         UUID PRIMARY KEY,
    rider_id        UUID NOT NULL,
    driver_id       UUID,
    state           VARCHAR(20) NOT NULL,
    version         INT DEFAULT 1,
    pickup_lat      DECIMAL(10, 7),
    pickup_lng      DECIMAL(10, 7),
    dest_lat        DECIMAL(10, 7),
    dest_lng        DECIMAL(10, 7),
    vehicle_type    VARCHAR(20),
    fare_estimate   DECIMAL(10, 2),
    fare_actual     DECIMAL(10, 2),
    surge_multiplier DECIMAL(3, 2) DEFAULT 1.00,
    started_at      TIMESTAMP,
    completed_at    TIMESTAMP,
    cancelled_at    TIMESTAMP,
    created_at      TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_trips_rider ON trips(rider_id, created_at DESC);
CREATE INDEX idx_trips_driver ON trips(driver_id, created_at DESC);
CREATE INDEX idx_trips_state ON trips(state) WHERE state NOT IN ('completed', 'cancelled');
```

### Ordering guarantee: single-writer per trip leg

```
Critical insight: Trip state updates for a single trip must come
from a single writer to avoid conflicts.

- "Driver accepts" -> written by matching service
- "Driver location update" -> written by location service
- "Trip started/completed" -> written by trip service
- "Fare calculated" -> written by billing service

Solution: Event sourcing with a single event log per trip
- All mutations go through a Kafka topic partitioned by trip_id
- Consumer processes events in order (single partition = ordering)
- State stored in Cassandra with optimistic concurrency (version field)
```

---

## Detailed Design Components

### Driver location pipeline

```
Driver App (4s interval)
    |
    v
API Gateway (rate limit: 1 req/3s per driver)
    |
    v
Location Service (stateless)
    ├──▶ Redis GEOADD (for GEORADIUS queries)
    ├──▶ Redis SET driver:{id}:coords (for trip tracking)
    └──▶ Kafka location_updates topic
              |
              v
         Consumer: Trip Tracker (updates ETA for active trips)
         Consumer: Analytics (driver utilization, heat maps)
```

### ETA calculation

```
When rider requests trip:
1. Find nearby drivers (Redis GEORADIUS)
2. For each candidate, compute ETA to pickup
3. ETA = distance / avg_speed_at_this_time_of_day
4. avg_speed from historical trip data for this road segment
5. Cache ETA computation results for 60 seconds

During trip:
1. Driver location updates every 4s
2. Recompute remaining distance via route API
3. ETA = remaining_distance / current_speed
4. Push ETA update to rider every 10s via WebSocket
```

### Ride request flow (full sequence)

```mermaid
sequenceDiagram
    participant R as Rider App
    participant API as API Gateway
    participant MS as Matching Service
    participant RS as Redis
    participant DB as Database
    participant DA as Driver App

    R->>API: POST /trips {pickup, dest, vehicle_type}
    API->>MS: request_ride(rider_id, pickup, dest)
    MS->>RS: GEORADIUS drivers_loc lng lat 5km
    RS-->>MS: nearby_drivers (sorted by distance)
    MS->>MS: filter available, score, sort top 3
    MS->>DB: INSERT trip (state=requested)
    MS->>DA: push ride_request to driver_1 (15s timeout)

    alt Driver accepts
        DA->>MS: POST /trips/{id}/accept
        MS->>DB: UPDATE state=accepted, driver_id=X
        MS->>R: notify: driver matched, ETA to pickup
    else Timeout
        MS->>DA: push ride_request to driver_2 (15s timeout)
        Note right of MS: repeat for driver_3 if needed
    end
```

---

## Common Mistakes

```
1. Global scan for nearby drivers
   -> Scanning all 5M drivers per request is O(N) and too slow
   -> Use Redis GEOADD/GEORADIUS for O(log N) proximity queries

2. Weak consistency on trip state
   -> Two concurrent updates can lose data (ABA problem)
   -> Use version field with compare-and-swap (optimistic locking)

3. Client-side location timestamp for ordering
   -> Client clocks drift; use server timestamp
   -> Store driver location updates with server-received timestamp

4. Synchronous fare calculation on trip request
   -> Fare estimate can be computed async and cached
   -> Actual fare requires route data from mapping service (can be slow)

5. No expiry on ride dispatch
   -> If driver never responds, ride hangs in "requested" state forever
   -> Always set a 15-30 second timeout on dispatch, then try next driver

6. Polling for driver location instead of push
   -> Rider app polling every second wastes bandwidth
   -> Use WebSocket push from server to rider app

7. Storing driver location history forever
   -> 5M drivers * 1 update/4s = 108 TB/year
   -> Retain only 7 days, aggregate older data for analytics

8. Ignoring edge cases: driver goes offline during trip
   -> If driver loses connection mid-trip, continue trip on server
   -> Driver reconnects, syncs location, trip continues
```

---

## Interview Questions and Answers

### Q1: How do you find nearby drivers in < 100ms?

```
Answer:
- Store driver locations in Redis with GEOADD (sorted set by geohash)
- GEORADIUS/GEoseARCH finds drivers within radius in O(log N + M)
- N = total drivers in city, M = results (typically < 50)
- Redis GEORADIUS returns in < 1ms for millions of entries
- Additional filter: check Redis hash driver:{id}:available = "true"
- Total latency: ~5-10ms for proximity + availability check
```

### Q2: How do you handle surge pricing?

```
Answer:
- City divided into ~1km grid cells
- Every 2 minutes, compute demand/supply ratio per cell
- demand = ride requests in last 5 min
- supply = available drivers in cell (from Redis GEORADIUS)
- Surge multiplier = f(demand/supply), capped at 3.0x
- Surge stored in Redis: surge:{cell_id} = multiplier
- Rider sees surge on map, accepts before requesting
- Surge applies to new requests only, not in-progress trips
```

### Q3: How do you ensure trip state consistency?

```
Answer:
- Trip state transitions use optimistic concurrency (version field)
- UPDATE trips SET state=X, version=version+1
  WHERE trip_id=Y AND version=current_version
- If rows_affected=0, someone else modified the trip (retry or fail)
- State machine enforces valid transitions (cannot go backward)
- Event sourcing: all mutations logged to Kafka partitioned by trip_id
- Single partition ensures ordering for a given trip
```

### Q4: Why geohash over quadtree for driver indexing?

```
Answer:
- Geohash: string prefix matching, trivially stored in Redis sorted sets
- Quadtree: tree traversal, requires custom data structure in memory
- Geohash neighbors share prefixes (fast neighbor lookup)
- Redis native support for geohash via GEO commands
- Quadtree better for: varying density (quadtree adapts cell size)
- Geohash better for: Redis-native, simpler implementation, good enough
  for city-level density (most cities have uniform enough distribution)
```

### Q5: How do you handle driver matching when all nearby drivers are busy?

```
Answer:
1. Expand search radius: 5km -> 10km -> 15km
2. Check adjacent geohash cells (already part of GEORADIUS)
3. If still no drivers: show "No drivers available" or "Estimated wait: X min"
4. Implement queue: rider waits, notified when driver becomes available
5. In high-demand areas: show surge pricing to balance supply/demand
```

### Q6: How do you track driver location during an active trip?

```
Answer:
- Driver app sends location every 4 seconds via WebSocket
- Location service updates Redis: SET driver:{id}:coords lat lng
- Trip tracker consumer reads location_updates from Kafka
- Recomputes ETA every 10 seconds based on current position
- Pushes trip_update to rider via WebSocket
- Driver coords stored for trip history (route reconstruction)
```

### Q7: How would you design the rating system?

```
Answer:
- After trip completes, rider rates driver (1-5 stars, optional comment)
- Driver also rates rider (1-5 stars, optional)
- Ratings stored in Postgres (relational, supports aggregation queries)
- Driver rating = weighted average of last N ratings (exponential decay)
- Newer ratings weighted more (recent behavior matters more)
- Rating displayed to matching service for driver scoring
- Low-rated drivers (< 4.2) get fewer ride requests (progressive penalty)
```

### Q8: How do you handle the case where a driver accepts a ride but doesn't move?

```
Answer:
- Monitor driver GPS updates after acceptance
- If no movement for 60 seconds after "en_route" state:
  - Send push notification: "Are you on your way?"
  - If no response in 30s: auto-cancel, re-match rider with new driver
  - Flag driver for review (possible app issue or bad actor)
- Rider sees real-time ETA; if ETA keeps increasing, can cancel
```

### Q9: How do you handle ride matching at scale during peak hours?

```
Answer:
- Peak: 83K matching requests/sec (estimated)
- Matching service is stateless, horizontally scalable
- Each request: Redis GEORADIUS (O(log N)) + filter + score
- Redis cluster: shard by geohash prefix (city-level sharding)
- Kafka buffers ride requests if matching service is saturated
- Priority queue: Premium rides matched first
- Pre-compute driver availability in hot zones (2-min cache)
```

### Q10: How do you prevent fraud (fake rides, ghost drivers)?

```
Answer:
- Verify driver location matches claimed position (GPS spoofing detection)
- Cross-reference phone GPS with accelerometer data
- Trip must start within 200m of pickup (geofence validation)
- Trip route must be reasonable (not 50km detour)
- Flag anomalies: multiple cancellations by same driver, unrealistic speeds
- Rate limiting: max 20 ride requests/hour per rider
- Driver identity verification: background check, vehicle photos
```

---

## Exercises

```
1. Implement geohash encoding and neighbor computation in Python:
   - Encode lat/lng to geohash (precision 6)
   - Compute 8 neighboring cells
   - Test with San Francisco coordinates

2. Design the Redis data model for driver locations:
   - Store 1M drivers with GEOADD
   - Write a function to find drivers within 5km
   - Measure query latency

3. Implement the trip state machine:
   - Define valid transitions
   - Implement version-based optimistic locking
   - Handle concurrent update attempts

4. Build a surge pricing calculator:
   - Input: demand/supply ratio per grid cell
   - Output: surge multiplier (capped at 3.0x)
   - Simulate 1 hour of peak demand

5. Design the matching algorithm:
   - Score drivers by distance, rating, acceptance rate
   - Implement dispatch with 15-second expiry
   - Handle the case where all drivers decline
```

---

## Summary

```
Uber is a geospatial real-time system built on:
- Redis GEOADD/GEORADIUS for O(log N) proximity queries (not global scan)
- Kafka for durable driver location streaming and event sourcing
- Geohash-based spatial indexing for efficient nearby-driver lookups
- Trip state machine with optimistic concurrency (version-based CAS)
- Surge pricing: demand/supply ratio per grid cell, updated every 2 min
- Single-writer per trip event log for ordering consistency
- Dispatch with expiry: 15-second timeout, then try next driver
- Presigned URLs for media (trip receipts, route images)

Key insight: The core challenge is geospatial indexing at scale. A naive
global scan of all drivers is O(N) and fails at Uber scale. Redis GEOADD
provides O(log N) proximity queries by maintaining a sorted skip-list,
making driver matching feasible in < 10ms even with millions of drivers.
```

---

## Next

Continue to `08-design-netflix.md` to learn how to design a video
streaming platform with adaptive bitrate streaming, CDN strategy,
and recommendation systems.
