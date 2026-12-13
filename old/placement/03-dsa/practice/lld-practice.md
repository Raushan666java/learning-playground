# Low-Level Design (LLD) & Object-Oriented Design Practice

> 6 complete design problems with full working code, UML reasoning, and interview talking points.
> Target: 10-12 LPA product company interviews (Amazon, Walmart, Flipkart, Microsoft).

---

## How to Use in Interviews

1. **Clarify requirements** (2-3 min): Ask about scope, constraints, scale
2. **Identify core actors** (3-5 min): Nouns become classes, verbs become methods
3. **Define interfaces** (5-10 min): API contract before implementation
4. **Draw relationships** (2-3 min): Inheritance, composition, dependency
5. **Handle edge cases** (5 min): Concurrency, failures, scale
6. **Code the core** (20-25 min): 1-2 key classes with full implementation

---

## Problem 1: Parking Lot System

### Requirements
- Multi-floor parking lot with different vehicle types (bike, car, truck)
- Parking spots: Small, Medium, Large
- Entry/exit with ticket system
- Pricing: per hour, different per vehicle type
- Display available spots in real-time

### Design Decisions
- **Strategy Pattern** for pricing (different pricing algorithms)
- **State Pattern** for parking spot (Available, Occupied, Reserved)
- **Factory Pattern** for creating parking spots per floor

### Class Diagram

```
ParkingLot (singleton)
  ├── List<Floor> floors
  ├── TicketMachine entryGate
  ├── TicketMachine exitGate
  └── PricingStrategy pricing

Floor
  ├── int floorNumber
  ├── List<ParkingSpot> spots
  └── Map<VehicleType, List<ParkingSpot>> spotIndex

ParkingSpot
  ├── int spotNumber
  ├── SpotType spotType
  ├── SpotStatus status
  └── Vehicle parkedVehicle

Vehicle
  ├── String licensePlate
  ├── VehicleType type
  └── VehicleSize size

Ticket
  ├── String ticketId
  ├── Vehicle vehicle
  ├── ParkingSpot spot
  ├── DateTime entryTime
  └── DateTime exitTime

PricingStrategy (interface)
  ├── calculate(ticket): double
  ├── HourlyPricing
  └── DynamicPricing
```

### Full Code

```python
"""
Parking Lot System - LLD
Interview target: Amazon, Walmart, Flipkart
Patterns: Singleton, Strategy, State, Factory
"""
from enum import Enum
from datetime import datetime, timedelta
from typing import Optional
import uuid


class VehicleType(Enum):
    BIKE = "bike"
    CAR = "car"
    TRUCK = "truck"


class SpotType(Enum):
    SMALL = "small"
    MEDIUM = "medium"
    LARGE = "large"


class SpotStatus(Enum):
    AVAILABLE = "available"
    OCCUPIED = "occupied"
    RESERVED = "reserved"


# Vehicle-to-Spot compatibility
VEHICLE_SPOT_MAP = {
    VehicleType.BIKE: [SpotType.SMALL],
    VehicleType.CAR: [SpotType.SMALL, SpotType.MEDIUM],
    VehicleType.TRUCK: [SpotType.LARGE],
}


class Vehicle:
    def __init__(self, license_plate: str, vehicle_type: VehicleType):
        self.license_plate = license_plate
        self.vehicle_type = vehicle_type

    def __repr__(self):
        return f"Vehicle({self.license_plate}, {self.vehicle_type.value})"


class ParkingSpot:
    def __init__(self, spot_number: int, spot_type: SpotType):
        self.spot_number = spot_number
        self.spot_type = spot_type
        self.status = SpotStatus.AVAILABLE
        self.parked_vehicle: Optional[Vehicle] = None

    def is_available(self) -> bool:
        return self.status == SpotStatus.AVAILABLE

    def assign(self, vehicle: Vehicle) -> bool:
        if not self.is_available():
            return False
        if vehicle.vehicle_type not in VEHICLE_SPOT_MAP[self.spot_type]:
            return False
        self.status = SpotStatus.OCCUPIED
        self.parked_vehicle = vehicle
        return True

    def release(self) -> Optional[Vehicle]:
        if self.status != SpotStatus.OCCUPIED:
            return None
        vehicle = self.parked_vehicle
        self.parked_vehicle = None
        self.status = SpotStatus.AVAILABLE
        return vehicle

    def __repr__(self):
        return f"Spot({self.spot_number}, {self.spot_type.value}, {self.status.value})"


class Ticket:
    def __init__(self, vehicle: Vehicle, spot: ParkingSpot):
        self.ticket_id = str(uuid.uuid4())[:8]
        self.vehicle = vehicle
        self.spot = spot
        self.entry_time = datetime.now()
        self.exit_time: Optional[datetime] = None

    def close_ticket(self):
        self.exit_time = datetime.now()

    def duration_hours(self) -> float:
        if self.exit_time:
            delta = self.exit_time - self.entry_time
        else:
            delta = datetime.now() - self.entry_time
        return max(delta.total_seconds() / 3600, 1.0)  # minimum 1 hour

    def __repr__(self):
        return f"Ticket({self.ticket_id}, {self.vehicle.license_plate})"


class PricingStrategy:
    """Base pricing strategy."""
    def calculate(self, ticket: Ticket) -> float:
        raise NotImplementedError


class HourlyPricing(PricingStrategy):
    RATES = {
        VehicleType.BIKE: 10,    # $10/hour
        VehicleType.CAR: 20,     # $20/hour
        VehicleType.TRUCK: 30,   # $30/hour
    }

    def calculate(self, ticket: Ticket) -> float:
        hours = ticket.duration_hours()
        rate = self.RATES.get(ticket.vehicle.vehicle_type, 20)
        return round(hours * rate, 2)


class DynamicPricing(PricingStrategy):
    """Peak hour pricing: 2x during 9AM-6PM, 1x otherwise."""
    RATES = {
        VehicleType.BIKE: 10,
        VehicleType.CAR: 20,
        VehicleType.TRUCK: 30,
    }

    def is_peak_hour(self, dt: datetime) -> bool:
        return 9 <= dt.hour < 18

    def calculate(self, ticket: Ticket) -> float:
        base_rate = self.RATES.get(ticket.vehicle.vehicle_type, 20)
        multiplier = 2.0 if self.is_peak_hour(ticket.entry_time) else 1.0
        hours = ticket.duration_hours()
        return round(hours * base_rate * multiplier, 2)


class Floor:
    def __init__(self, floor_number: int, small_spots: int, medium_spots: int, large_spots: int):
        self.floor_number = floor_number
        self.spots: list[ParkingSpot] = []
        self._init_spots(small_spots, medium_spots, large_spots)

    def _init_spots(self, small: int, medium: int, large: int):
        spot_num = 1
        for _ in range(small):
            self.spots.append(ParkingSpot(spot_num, SpotType.SMALL))
            spot_num += 1
        for _ in range(medium):
            self.spots.append(ParkingSpot(spot_num, SpotType.MEDIUM))
            spot_num += 1
        for _ in range(large):
            self.spots.append(ParkingSpot(spot_num, SpotType.LARGE))
            spot_num += 1

    def find_spot(self, vehicle_type: VehicleType) -> Optional[ParkingSpot]:
        compatible_types = VEHICLE_SPOT_MAP[vehicle_type]
        for spot in self.spots:
            if spot.is_available() and spot.spot_type in compatible_types:
                return spot
        return None

    def available_count(self) -> dict[SpotType, int]:
        counts = {st: 0 for st in SpotType}
        for spot in self.spots:
            if spot.is_available():
                counts[spot.spot_type] += 1
        return counts

    def total_available(self) -> int:
        return sum(1 for s in self.spots if s.is_available())


class ParkingLot:
    """Singleton parking lot."""
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self, floors: list[Floor] = None, pricing: PricingStrategy = None):
        if hasattr(self, '_initialized'):
            return
        self.floors = floors or []
        self.pricing = pricing or HourlyPricing()
        self.active_tickets: dict[str, Ticket] = {}  # ticket_id -> Ticket
        self.ticket_history: list[Ticket] = []
        self._initialized = True

    def park_vehicle(self, vehicle: Vehicle) -> Optional[Ticket]:
        for floor in self.floors:
            spot = floor.find_spot(vehicle.vehicle_type)
            if spot:
                spot.assign(vehicle)
                ticket = Ticket(vehicle, spot)
                self.active_tickets[ticket.ticket_id] = ticket
                print(f"Parked {vehicle} at Floor {floor.floor_number}, Spot {spot.spot_number}")
                return ticket
        print(f"No spot available for {vehicle}")
        return None

    def remove_vehicle(self, ticket_id: str) -> Optional[float]:
        ticket = self.active_tickets.get(ticket_id)
        if not ticket:
            print(f"Invalid ticket: {ticket_id}")
            return None
        ticket.close_ticket()
        ticket.spot.release()
        amount = self.pricing.calculate(ticket)
        del self.active_tickets[ticket_id]
        self.ticket_history.append(ticket)
        print(f"Removed {ticket.vehicle} | Duration: {ticket.duration_hours():.1f}h | Charge: ${amount}")
        return amount

    def display_availability(self):
        print("\n=== Parking Lot Status ===")
        for floor in self.floors:
            counts = floor.available_count()
            total = floor.total_available()
            parts = [f"{t.value}: {c}" for t, c in counts.items() if c > 0]
            print(f"  Floor {floor.floor_number}: {total} spots available ({', '.join(parts)})")
        print()


# --- Demo ---
def demo():
    # Create floors
    floor1 = Floor(1, small_spots=5, medium_spots=5, large_spots=2)
    floor2 = Floor(2, small_spots=5, medium_spots=5, large_spots=2)

    lot = ParkingLot(floors=[floor1, floor2], pricing=HourlyPricing())

    # Park vehicles
    v1 = Vehicle("MH-12-AB-1234", VehicleType.CAR)
    v2 = Vehicle("MH-12-CD-5678", VehicleType.BIKE)
    v3 = Vehicle("MH-12-EF-9012", VehicleType.TRUCK)

    t1 = lot.park_vehicle(v1)
    t2 = lot.park_vehicle(v2)
    t3 = lot.park_vehicle(v3)

    lot.display_availability()

    # Remove one
    if t1:
        lot.remove_vehicle(t1.ticket_id)

    lot.display_availability()


if __name__ == "__main__":
    demo()
```

### Interview Talking Points
- **Why Singleton?** Only one parking lot exists physically. In distributed systems, this becomes a database constraint.
- **Why Strategy for pricing?** Business rules change frequently (peak hours, discounts, member pricing). Strategy lets you swap without touching parking logic.
- **Scalability:** For 10,000+ spots, add a `ParkingLotService` with database-backed spot tracking and real-time WebSocket updates.
- **Concurrency:** Use database transactions with row-level locking when assigning spots to prevent double-booking.

---

## Problem 2: Rate Limiter

### Requirements
- Rate limit API clients by IP, user ID, or API key
- Support multiple algorithms: Fixed Window, Sliding Window, Token Bucket
- Configurable limits: requests per second/minute/hour
- Return proper HTTP 429 responses with retry-after headers

### Design Decisions
- **Strategy Pattern** for algorithms (swap without touching limiter logic)
- **Decorator Pattern** to apply rate limiting to any endpoint
- **Chain of Responsibility** to check multiple limiters (per-IP + per-user + per-endpoint)

### Class Diagram

```
RateLimiter (interface)
  ├── allow(key: string): RateLimitResult
  ├── FixedWindowLimiter
  ├── SlidingWindowLimiter
  └── TokenBucketLimiter

RateLimitResult
  ├── bool allowed
  ├── int remaining
  ├── int resetAt (unix timestamp)
  └── int retryAfter (seconds)

RateLimitConfig
  ├── int maxRequests
  ├── int windowSeconds
  └── AlgorithmType algorithm

RateLimitMiddleware
  ├── List<RateLimiter> limiters
  └── handle(request): response
```

### Full Code

```python
"""
Rate Limiter - LLD
Interview target: Amazon, Stripe, Cloudflare
Patterns: Strategy, Decorator, Chain of Responsibility
"""
import time
from collections import defaultdict
from threading import Lock
from typing import Optional
from dataclasses import dataclass
from enum import Enum


class AlgorithmType(Enum):
    FIXED_WINDOW = "fixed_window"
    SLIDING_WINDOW = "sliding_window"
    TOKEN_BUCKET = "token_bucket"


@dataclass
class RateLimitResult:
    allowed: bool
    remaining: int
    limit: int
    reset_at: float  # unix timestamp
    retry_after: Optional[int] = None  # seconds


@dataclass
class RateLimitConfig:
    max_requests: int
    window_seconds: int
    algorithm: AlgorithmType = AlgorithmType.SLIDING_WINDOW


class RateLimiter:
    """Base rate limiter interface."""
    def allow(self, key: str) -> RateLimitResult:
        raise NotImplementedError


class FixedWindowLimiter(RateLimiter):
    """Fixed window: counts requests in fixed time buckets."""

    def __init__(self, config: RateLimitConfig):
        self.config = config
        self.windows: dict[str, dict] = defaultdict(lambda: {"count": 0, "window_start": 0})
        self.lock = Lock()

    def allow(self, key: str) -> RateLimitResult:
        now = time.time()
        window_start = now - (now % self.config.window_seconds)
        window_end = window_start + self.config.window_seconds

        with self.lock:
            w = self.windows[key]
            if w["window_start"] != window_start:
                w["count"] = 0
                w["window_start"] = window_start

            w["count"] += 1
            remaining = max(0, self.config.max_requests - w["count"])

            if w["count"] > self.config.max_requests:
                return RateLimitResult(
                    allowed=False,
                    remaining=0,
                    limit=self.config.max_requests,
                    reset_at=window_end,
                    retry_after=int(window_end - now),
                )

            return RateLimitResult(
                allowed=True,
                remaining=remaining,
                limit=self.config.max_requests,
                reset_at=window_end,
            )


class SlidingWindowLimiter(RateLimiter):
    """Sliding window log: precise but memory-heavy."""

    def __init__(self, config: RateLimitConfig):
        self.config = config
        self.requests: dict[str, list[float]] = defaultdict(list)
        self.lock = Lock()

    def allow(self, key: str) -> RateLimitResult:
        now = time.time()
        window_start = now - self.config.window_seconds

        with self.lock:
            # Remove expired entries
            self.requests[key] = [t for t in self.requests[key] if t > window_start]

            if len(self.requests[key]) < self.config.max_requests:
                self.requests[key].append(now)
                remaining = self.config.max_requests - len(self.requests[key])
                return RateLimitResult(
                    allowed=True,
                    remaining=remaining,
                    limit=self.config.max_requests,
                    reset_at=now + self.config.window_seconds,
                )

            # Denied: oldest request determines retry-after
            oldest = self.requests[key][0]
            retry_after = int(oldest + self.config.window_seconds - now) + 1
            return RateLimitResult(
                allowed=False,
                remaining=0,
                limit=self.config.max_requests,
                reset_at=oldest + self.config.window_seconds,
                retry_after=retry_after,
            )


class TokenBucketLimiter(RateLimiter):
    """Token bucket: allows bursts while maintaining average rate."""

    def __init__(self, config: RateLimitConfig, refill_rate: Optional[float] = None):
        self.config = config
        self.refill_rate = refill_rate or (config.max_requests / config.window_seconds)
        self.buckets: dict[str, dict] = {}
        self.lock = Lock()

    def _get_bucket(self, key: str) -> dict:
        if key not in self.buckets:
            self.buckets[key] = {
                "tokens": float(self.config.max_requests),
                "last_refill": time.time(),
            }
        return self.buckets[key]

    def _refill(self, bucket: dict):
        now = time.time()
        elapsed = now - bucket["last_refill"]
        new_tokens = elapsed * self.refill_rate
        bucket["tokens"] = min(self.config.max_requests, bucket["tokens"] + new_tokens)
        bucket["last_refill"] = now

    def allow(self, key: str) -> RateLimitResult:
        with self.lock:
            bucket = self._get_bucket(key)
            self._refill(bucket)

            if bucket["tokens"] >= 1:
                bucket["tokens"] -= 1
                return RateLimitResult(
                    allowed=True,
                    remaining=int(bucket["tokens"]),
                    limit=self.config.max_requests,
                    reset_at=time.time() + self.config.window_seconds,
                )

            # Calculate when next token arrives
            wait_time = (1 - bucket["tokens"]) / self.refill_rate
            return RateLimitResult(
                allowed=False,
                remaining=0,
                limit=self.config.max_requests,
                reset_at=time.time() + wait_time,
                retry_after=int(wait_time) + 1,
            )


class CompositeRateLimiter(RateLimiter):
    """Chain multiple limiters: all must pass for request to be allowed."""

    def __init__(self, limiters: list[RateLimiter]):
        self.limiters = limiters

    def allow(self, key: str) -> RateLimitResult:
        worst_result = None
        for limiter in self.limiters:
            result = limiter.allow(key)
            if not result.allowed:
                return result
            if worst_result is None or result.remaining < worst_result.remaining:
                worst_result = result
        return worst_result or RateLimitResult(True, 999, 999, time.time() + 60)


# --- Demo ---
def demo():
    print("=== Fixed Window Limiter ===")
    fw = FixedWindowLimiter(RateLimitConfig(max_requests=3, window_seconds=10))
    for i in range(5):
        r = fw.allow("user_123")
        print(f"  Request {i+1}: allowed={r.allowed}, remaining={r.remaining}")

    print("\n=== Token Bucket Limiter ===")
    tb = TokenBucketLimiter(RateLimitConfig(max_requests=5, window_seconds=10))
    for i in range(7):
        r = tb.allow("user_456")
        print(f"  Request {i+1}: allowed={r.allowed}, remaining={r.remaining}")

    print("\n=== Sliding Window Limiter ===")
    sw = SlidingWindowLimiter(RateLimitConfig(max_requests=3, window_seconds=5))
    for i in range(5):
        r = sw.allow("user_789")
        print(f"  Request {i+1}: allowed={r.allowed}, remaining={r.remaining}")


if __name__ == "__main__":
    demo()
```

### Interview Talking Points
- **Fixed Window** is simplest but has burst problem at window boundaries (2x traffic at boundary).
- **Sliding Window** is precise but stores every timestamp — O(n) memory per key.
- **Token Bucket** is best for APIs: allows bursts (up to bucket size) while maintaining average rate.
- **Redis implementation:** Use `MULTI/EXEC` transactions for atomic operations, or Lua scripts for complex logic.
- **Distributed rate limiting:** Use Redis with sliding window counters (approximation) or consistent hashing.

---

## Problem 3: Elevator System

### Requirements
- Multiple elevators in a building
- Support UP/DOWN/IDLE states
- External buttons (up/down per floor) and internal buttons (floor selection)
- Efficient scheduling: SCAN algorithm (elevator moves in current direction, serves all requests in that direction before reversing)

### Design Decisions
- **State Pattern** for elevator states (Idle, MovingUp, MovingDown, DoorOpen)
- **Observer Pattern** for floor button presses notifying elevators
- **Singleton** for the elevator controller

### Full Code

```python
"""
Elevator System - LLD
Interview target: Amazon, Microsoft
Patterns: State, Observer, Singleton
"""
from enum import Enum
from typing import Optional


class Direction(Enum):
    UP = "up"
    DOWN = "down"
    IDLE = "idle"


class ElevatorState(Enum):
    IDLE = "idle"
    MOVING_UP = "moving_up"
    MOVING_DOWN = "moving_down"
    DOOR_OPEN = "door_open"


class Elevator:
    def __init__(self, elevator_id: int, total_floors: int):
        self.elevator_id = elevator_id
        self.total_floors = total_floors
        self.current_floor = 1
        self.direction = Direction.IDLE
        self.state = ElevatorState.IDLE
        self.requests: set[int] = set()  # floors to visit
        self.stopped_floors: set[int] = set()  # floors that pressed up/down

    def add_request(self, floor: int):
        if 1 <= floor <= self.total_floors:
            self.requests.add(floor)
            self._update_direction()

    def add_external_request(self, floor: int, direction: Direction):
        self.stopped_floors.add(floor)
        self.requests.add(floor)
        self._update_direction()

    def _update_direction(self):
        if not self.requests:
            self.direction = Direction.IDLE
            self.state = ElevatorState.IDLE
            return

        if self.direction == Direction.IDLE:
            if max(self.requests) > self.current_floor:
                self.direction = Direction.UP
            elif min(self.requests) < self.current_floor:
                self.direction = Direction.DOWN
            else:
                self.direction = Direction.IDLE

    def move_one_floor(self):
        if self.state == ElevatorState.IDLE:
            return

        if self.direction == Direction.UP:
            self.current_floor += 1
            if self.current_floor in self.requests:
                self._stop_at_floor()
        elif self.direction == Direction.DOWN:
            self.current_floor -= 1
            if self.current_floor in self.requests:
                self._stop_at_floor()

        # Reverse at boundaries
        if self.current_floor == self.total_floors:
            self.direction = Direction.DOWN
        elif self.current_floor == 1:
            self.direction = Direction.UP

        self._update_direction()

    def _stop_at_floor(self):
        self.state = ElevatorState.DOOR_OPEN
        self.requests.discard(self.current_floor)
        self.stopped_floors.discard(self.current_floor)
        print(f"  Elevator {self.elevator_id}: Stopped at floor {self.current_floor}")
        self.state = ElevatorState.MOVING_UP if self.direction == Direction.UP else ElevatorState.MOVING_DOWN

    def status(self) -> dict:
        return {
            "id": self.elevator_id,
            "floor": self.current_floor,
            "direction": self.direction.value,
            "state": self.state.value,
            "pending": sorted(self.requests),
        }


class ElevatorController:
    """Singleton controller managing multiple elevators."""

    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self, num_elevators: int = 3, total_floors: int = 10):
        if hasattr(self, '_initialized'):
            return
        self.elevators = [Elevator(i, total_floors) for i in range(1, num_elevators + 1)]
        self.total_floors = total_floors
        self._initialized = True

    def request_elevator(self, floor: int, direction: Direction):
        """External button pressed."""
        elevator = self._find_best_elevator(floor, direction)
        if elevator:
            elevator.add_external_request(floor, direction)
            print(f"Floor {floor} ({direction.value}): Assigned to Elevator {elevator.elevator_id}")

    def select_floor(self, elevator_id: int, floor: int):
        """Internal button pressed."""
        for e in self.elevators:
            if e.elevator_id == elevator_id:
                e.add_request(floor)
                break

    def _find_best_elevator(self, floor: int, direction: Direction) -> Optional[Elevator]:
        """Simple SCAN: prefer elevator going same direction and closest."""
        best = None
        best_distance = float('inf')

        for e in self.elevators:
            distance = abs(e.current_floor - floor)
            same_direction = (e.direction == direction)
            moving_toward = (
                (direction == Direction.UP and e.current_floor <= floor) or
                (direction == Direction.DOWN and e.current_floor >= floor)
            )

            # Prefer: moving toward us in same direction, then closest idle
            if same_direction and moving_toward and distance < best_distance:
                best = e
                best_distance = distance
            elif e.direction == Direction.IDLE and distance < best_distance:
                best = e
                best_distance = distance

        return best or self.elevators[0]  # fallback to first elevator

    def tick(self):
        """Advance all elevators by one step."""
        for e in self.elevators:
            e.move_one_floor()

    def display(self):
        print("\n=== Elevator Status ===")
        for e in self.elevators:
            s = e.status()
            print(f"  Elevator {s['id']}: Floor {s['floor']} | {s['direction']} | {s['state']} | Pending: {s['pending']}")


# --- Demo ---
def demo():
    controller = ElevatorController(num_elevators=2, total_floors=10)

    # External requests
    controller.request_elevator(5, Direction.UP)
    controller.request_elevator(8, Direction.DOWN)
    controller.request_elevator(3, Direction.UP)

    # Internal requests
    controller.select_floor(1, 10)
    controller.select_floor(2, 1)

    # Simulate movement
    for tick in range(20):
        controller.tick()
    controller.display()


if __name__ == "__main__":
    demo()
```

### Interview Talking Points
- **Why SCAN algorithm?** It's the standard elevator algorithm (same as disk scheduling). Prevents starvation.
- **State Pattern:** Each state (Idle, MovingUp, MovingDown, DoorOpen) has different behavior. Without it, you'd have a giant if-else block.
- **Scalability:** For a 100-floor building with 20 elevators, add a dispatch algorithm (like the one in real buildings: zone-based, destination dispatch).
- **Concurrency:** Each elevator runs in its own thread. The controller uses a lock to manage shared state.

---

## Problem 4: URL Shortener

### Requirements
- Shorten long URLs to ~7-character codes
- Redirect short URLs to original
- Custom aliases (optional)
- Expiry (optional)
- Analytics: click count, referrer, timestamp

### Design Decisions
- **Base62 encoding** for short codes (a-z, A-Z, 0-9)
- **Database** for persistence (in-memory dict for demo)
- **Singleton** for the service

### Full Code

```python
"""
URL Shortener - LLD
Interview target: Amazon, Google, Bitly
Patterns: Singleton, Factory, Hashing
"""
import hashlib
import string
import time
from typing import Optional
from dataclasses import dataclass, field


BASE62 = string.ascii_letters + string.digits  # a-z A-Z 0-9


@dataclass
class ShortenedURL:
    original_url: str
    short_code: str
    created_at: float = field(default_factory=time.time)
    expires_at: Optional[float] = None
    clicks: int = 0
    click_log: list[dict] = field(default_factory=list)

    def is_expired(self) -> bool:
        return self.expires_at is not None and time.time() > self.expires_at

    def record_click(self, referrer: str = "direct"):
        self.clicks += 1
        self.click_log.append({
            "timestamp": time.time(),
            "referrer": referrer,
        })


class URLShortener:
    """Singleton URL shortener service."""

    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self, base_url: str = "https://short.ly"):
        if hasattr(self, '_initialized'):
            return
        self.base_url = base_url
        self.url_to_code: dict[str, str] = {}  # original -> short_code
        self.code_to_url: dict[str, ShortenedURL] = {}  # short_code -> ShortenedURL
        self._counter = 0
        self._initialized = True

    def _encode_base62(self, num: int) -> str:
        if num == 0:
            return BASE62[0]
        result = []
        while num > 0:
            result.append(BASE62[num % 62])
            num //= 62
        return ''.join(reversed(result))

    def _generate_code(self, url: str) -> str:
        """Generate 7-char code from URL hash."""
        self._counter += 1
        hash_input = f"{url}{self._counter}{time.time()}"
        hash_hex = hashlib.md5(hash_input.encode()).hexdigest()
        hash_int = int(hash_hex[:12], 16)  # take first 12 hex chars
        return self._encode_base62(hash_int)[:7]

    def shorten(self, url: str, custom_alias: Optional[str] = None,
                expiry_seconds: Optional[int] = None) -> str:
        """Shorten a URL and return the short code."""
        # Check if already shortened
        if url in self.url_to_code:
            existing = self.url_to_code[url]
            entry = self.code_to_url[existing]
            if not entry.is_expired():
                return existing

        # Use custom alias or generate
        code = custom_alias if custom_alias else self._generate_code(url)

        if code in self.code_to_url:
            raise ValueError(f"Code '{code}' already exists")

        expires_at = time.time() + expiry_seconds if expiry_seconds else None
        entry = ShortenedURL(original_url=url, short_code/code, expires_at=expires_at)

        self.url_to_code[url] = code
        self.code_to_url[code] = entry

        short_url = f"{self.base_url}/{code}"
        print(f"Shortened: {url} -> {short_url}")
        return short_url

    def redirect(self, code: str, referrer: str = "direct") -> Optional[str]:
        """Resolve short code to original URL."""
        entry = self.code_to_url.get(code)
        if not entry:
            print(f"Code '{code}' not found")
            return None
        if entry.is_expired():
            print(f"Code '{code}' has expired")
            return None
        entry.record_click(referrer)
        return entry.original_url

    def analytics(self, code: str) -> Optional[dict]:
        """Get click analytics for a short code."""
        entry = self.code_to_url.get(code)
        if not entry:
            return None
        return {
            "short_code": code,
            "original_url": entry.original_url,
            "total_clicks": entry.clicks,
            "created_at": time.ctime(entry.created_at),
            "expires_at": time.ctime(entry.expires_at) if entry.expires_at else "never",
            "recent_clicks": entry.click_log[-5:],
        }

    def list_active(self) -> list[dict]:
        """List all non-expired URLs."""
        result = []
        for code, entry in self.code_to_url.items():
            if not entry.is_expired():
                result.append({
                    "code": code,
                    "url": entry.original_url,
                    "clicks": entry.clicks,
                })
        return result


# --- Demo ---
def demo():
    service = URLShortener()

    # Shorten URLs
    code1 = service.shorten("https://www.example.com/very/long/path?query=123&ref=abc")
    code2 = service.shorten("https://github.com/user/repo/issues/42", custom_alias="gh42")

    # Redirect
    url = service.redirect(code1, referrer="twitter.com")
    print(f"Redirected: {url}")

    # Multiple clicks
    for ref in ["google.com", "linkedin.com", "direct"]:
        service.redirect(code1, referrer=ref)

    # Analytics
    print(f"\nAnalytics: {service.analytics(code1)}")
    print(f"Active URLs: {service.list_active()}")


if __name__ == "__main__":
    demo()
```

### Interview Talking Points
- **Base62 vs Base64:** Base62 avoids special characters, safe for URLs. Base64 has `+/=` which need escaping.
- **Collision handling:** MD5 hash + counter ensures uniqueness. In production, use a database sequence or UUID.
- **Scalability:** For 1B URLs, use a distributed ID generator (Snowflake) and shard by hash(code).
- **Analytics:** Click logs go to Kafka/SQS, processed by streaming pipeline for real-time dashboards.

---

## Problem 5: Chat System (Simplified WhatsApp)

### Requirements
- 1-on-1 messaging and group chats
- Message status: sent, delivered, read
- Online/offline status
- Message history

### Design Decisions
- **Observer Pattern** for online status notifications
- **Strategy Pattern** for message storage (in-memory, database)
- **WebSocket** abstraction for real-time delivery

### Full Code

```python
"""
Chat System - LLD
Interview target: Meta, WhatsApp, Telegram
Patterns: Observer, Strategy, Factory
"""
from enum import Enum
from datetime import datetime
from typing import Optional
from dataclasses import dataclass, field
import uuid


class MessageStatus(Enum):
    SENT = "sent"
    DELIVERED = "delivered"
    READ = "read"


@dataclass
class Message:
    message_id: str = field(default_factory=lambda: str(uuid.uuid4())[:8])
    sender_id: str = ""
    content: str = ""
    timestamp: datetime = field(default_factory=datetime.now)
    status: MessageStatus = MessageStatus.SENT
    chat_id: str = ""

    def mark_delivered(self):
        self.status = MessageStatus.DELIVERED

    def mark_read(self):
        self.status = MessageStatus.READ


class User:
    def __init__(self, user_id: str, name: str):
        self.user_id = user_id
        self.name = name
        self.is_online = False
        self.contacts: set[str] = set()
        self._observers: list = []

    def go_online(self):
        self.is_online = True
        self._notify_status()

    def go_offline(self):
        self.is_online = False
        self._notify_status()

    def add_observer(self, observer):
        self._observers.append(observer)

    def _notify_status(self):
        for obs in self._observers:
            obs.on_status_change(self.user_id, self.is_online)

    def __repr__(self):
        status = "online" if self.is_online else "offline"
        return f"User({self.user_id}, {self.name}, {status})"


class Chat:
    def __init__(self, chat_id: str, participants: list[str], is_group: bool = False,
                 group_name: str = ""):
        self.chat_id = chat_id
        self.participants = set(participants)
        self.is_group = is_group
        self.group_name = group_name
        self.messages: list[Message] = []
        self._delivery_callbacks: dict[str, callable] = {}

    def add_message(self, message: Message) -> Message:
        message.chat_id = self.chat_id
        self.messages.append(message)
        return message

    def get_messages(self, limit: int = 50) -> list[Message]:
        return self.messages[-limit:]

    def get_unread_count(self, user_id: str) -> int:
        return sum(
            1 for m in self.messages
            if m.sender_id != user_id and m.status != MessageStatus.READ
        )

    def __repr__(self):
        name = self.group_name if self.is_group else f"Chat({', '.join(self.participants)})"
        return f"{name} | {len(self.messages)} messages"


class ChatService:
    """Main chat service managing users and chats."""

    def __init__(self):
        self.users: dict[str, User] = {}
        self.chats: dict[str, Chat] = {}
        self.user_chats: dict[str, set[str]] = {}  # user_id -> set of chat_ids

    def create_user(self, user_id: str, name: str) -> User:
        user = User(user_id, name)
        self.users[user_id] = user
        self.user_chats[user_id] = set()
        return user

    def create_chat(self, participant_ids: list[str], is_group: bool = False,
                    group_name: str = "") -> Chat:
        chat_id = str(uuid.uuid4())[:8]
        chat = Chat(chat_id, participant_ids, is_group, group_name)
        self.chats[chat_id] = chat
        for uid in participant_ids:
            self.user_chats.setdefault(uid, set()).add(chat_id)
        return chat

    def send_message(self, sender_id: str, chat_id: str, content: str) -> Optional[Message]:
        chat = self.chats.get(chat_id)
        if not chat or sender_id not in chat.participants:
            print(f"Cannot send: invalid chat or sender")
            return None

        msg = Message(sender_id=sender_id, content=content)
        chat.add_message(msg)

        # Simulate delivery to online participants
        for pid in chat.participants:
            if pid != sender_id:
                user = self.users.get(pid)
                if user and user.is_online:
                    msg.mark_delivered()
                    print(f"  Delivered to {user.name}")

        print(f"  {sender_id} -> {chat_id}: {content}")
        return msg

    def mark_read(self, user_id: str, chat_id: str):
        chat = self.chats.get(chat_id)
        if not chat:
            return
        for msg in chat.messages:
            if msg.sender_id != user_id and msg.status != MessageStatus.READ:
                msg.mark_read()

    def get_user_chats(self, user_id: str) -> list[Chat]:
        chat_ids = self.user_chats.get(user_id, set())
        return [self.chats[cid] for cid in chat_ids if cid in self.chats]

    def display_chat(self, chat_id: str):
        chat = self.chats.get(chat_id)
        if not chat:
            return
        print(f"\n=== {chat} ===")
        for msg in chat.messages[-10:]:
            sender = self.users.get(msg.sender_id)
            name = sender.name if sender else msg.sender_id
            print(f"  [{msg.status.value}] {name}: {msg.content}")


# --- Demo ---
def demo():
    service = ChatService()

    # Create users
    alice = service.create_user("alice", "Alice")
    bob = service.create_user("bob", "Bob")
    charlie = service.create_user("charlie", "Charlie")

    # Create 1-on-1 chat
    chat1 = service.create_chat(["alice", "bob"])
    print(f"Created: {chat1}")

    # Create group chat
    group = service.create_chat(["alice", "bob", "charlie"], is_group=True, group_name="Project Team")
    print(f"Created: {group}")

    # Go online
    alice.go_online()
    bob.go_online()

    # Send messages
    service.send_message("alice", chat1.chat_id, "Hey Bob!")
    service.send_message("bob", chat1.chat_id, "Hi Alice!")
    service.send_message("alice", group.chat_id, "Team update: deadline is Friday")

    # Display
    service.display_chat(chat1.chat_id)
    service.display_chat(group.chat_id)

    # Unread count
    print(f"\nBob's unread in group: {group.get_unread_count('bob')}")


if __name__ == "__main__":
    demo()
```

### Interview Talking Points
- **Message delivery:** In production, use WebSocket for online users, push notifications for offline.
- **Message status:** Three-state (sent/delivered/read) requires tracking per recipient. Use a `MessageStatus` table.
- **Scalability:** Shard chats by `chat_id`. Store messages in Cassandra (write-heavy, time-series access pattern).
- **Group chats:** For 1000+ member groups, use fan-out on write (pre-compute timelines) vs fan-out on read (compute at query time).

---

## Problem 6: Leaderboard System

### Requirements
- Real-time leaderboard for a game/contest
- Add/update player scores
- Get top N players
- Get player rank
- Handle millions of players

### Design Decisions
- **Sorted Container** (like Redis Sorted Set) for O(log N) operations
- **Sharding** for scale: partition by score range
- **Cache** for top-N queries (hot data)

### Full Code

```python
"""
Leaderboard System - LLD
Interview target: Google, gaming companies, LeetCode
Patterns: Sorted Container, Cache, Strategy
"""
import time
from typing import Optional
from dataclasses import dataclass
from bisect import bisect_left, insort


@dataclass
class PlayerScore:
    player_id: str
    score: float
    timestamp: float = 0.0

    def __post_init__(self):
        if self.timestamp == 0:
            self.timestamp = time.time()

    def __lt__(self, other):
        if self.score != other.score:
            return self.score > other.score  # higher score = "less" (earlier in sorted list)
        return self.timestamp < other.timestamp  # earlier timestamp = higher rank


class Leaderboard:
    """In-memory leaderboard using sorted list."""

    def __init__(self):
        self.scores: dict[str, PlayerScore] = {}
        self.sorted_players: list[PlayerScore] = []
        self._cache: Optional[dict] = None

    def add_score(self, player_id: str, score: float):
        """Add or update a player's score."""
        old = self.scores.get(player_id)
        if old:
            # Remove old entry from sorted list
            idx = bisect_left(self.sorted_players, old)
            if idx < len(self.sorted_players) and self.sorted_players[idx].player_id == player_id:
                self.sorted_players.pop(idx)

        entry = PlayerScore(player_id=player_id, score=score)
        self.scores[player_id] = entry
        insort(self.sorted_players, entry)
        self._invalidate_cache()

    def get_rank(self, player_id: str) -> Optional[int]:
        """Get 1-based rank of a player."""
        entry = self.scores.get(player_id)
        if not entry:
            return None
        idx = bisect_left(self.sorted_players, entry)
        # Verify it's the right player
        if idx < len(self.sorted_players) and self.sorted_players[idx].player_id == player_id:
            return idx + 1
        # Fallback: linear search
        for i, p in enumerate(self.sorted_players):
            if p.player_id == player_id:
                return i + 1
        return None

    def get_top_n(self, n: int = 10) -> list[dict]:
        """Get top N players."""
        if self._cache and "top" in self._cache and self._cache["top_n"] >= n:
            return self._cache["top"][:n]

        result = []
        for i, p in enumerate(self.sorted_players[:n]):
            result.append({
                "rank": i + 1,
                "player_id": p.player_id,
                "score": p.score,
            })

        self._cache = {"top": result, "top_n": n}
        return result

    def get_surrounding(self, player_id: str, n: int = 5) -> list[dict]:
        """Get N players around the given player (for mobile leaderboard UI)."""
        rank = self.get_rank(player_id)
        if not rank:
            return []

        start = max(0, rank - 1 - n)
        end = min(len(self.sorted_players), rank - 1 + n + 1)

        result = []
        for i in range(start, end):
            p = self.sorted_players[i]
            result.append({
                "rank": i + 1,
                "player_id": p.player_id,
                "score": p.score,
                "is_you": p.player_id == player_id,
            })
        return result

    def _invalidate_cache(self):
        self._cache = None

    def __len__(self):
        return len(self.sorted_players)

    def display(self, top_n: int = 10):
        print(f"\n=== Leaderboard (Top {top_n}) ===")
        for entry in self.get_top_n(top_n):
            print(f"  #{entry['rank']:>3} {entry['player_id']:>15}  {entry['score']:>10}")


class TieredLeaderboard:
    """Leaderboard with tier promotions/demotions (like competitive gaming)."""

    TIERS = {"Bronze": 0, "Silver": 1000, "Gold": 5000, "Platinum": 10000, "Diamond": 25000}

    def __init__(self):
        self.leaderboards: dict[str, Leaderboard] = {tier: Leaderboard() for tier in self.TIERS}

    def add_score(self, player_id: str, score: float):
        tier = self._get_tier(score)
        self.leaderboards[tier].add_score(player_id, score)

    def get_tier(self, player_id: str) -> Optional[str]:
        for tier, lb in self.leaderboards.items():
            if player_id in lb.scores:
                return tier
        return None

    def _get_tier(self, score: float) -> str:
        tier = "Bronze"
        for name, threshold in sorted(self.TIERS.items(), key=lambda x: x[1], reverse=True):
            if score >= threshold:
                tier = name
                break
        return tier

    def display_all(self):
        for tier in ["Diamond", "Platinum", "Gold", "Silver", "Bronze"]:
            lb = self.leaderboards[tier]
            if len(lb) > 0:
                print(f"\n--- {tier} Tier ({len(lb)} players) ---")
                lb.display(top_n=5)


# --- Demo ---
def demo():
    lb = Leaderboard()

    # Add scores
    players = [
        ("alice", 9500), ("bob", 8200), ("charlie", 11000),
        ("diana", 7800), ("eve", 9800), ("frank", 6500),
        ("grace", 12000), ("hank", 8900), ("ivy", 7200),
        ("jack", 10500), ("karen", 9100), ("leo", 8400),
    ]

    for pid, score in players:
        lb.add_score(pid, score)

    lb.display(top_n=10)

    # Get specific rank
    rank = lb.get_rank("eve")
    print(f"\nEve's rank: #{rank}")

    # Get surrounding
    print("\nEve's surrounding:")
    for entry in lb.get_surrounding("eve", n=3):
        marker = " (YOU)" if entry["is_you"] else ""
        print(f"  #{entry['rank']:>3} {entry['player_id']:>15}  {entry['score']:>10}{marker}")

    # Tiered leaderboard
    print("\n\n=== Tiered Leaderboard ===")
    tl = TieredLeaderboard()
    for pid, score in players:
        tl.add_score(pid, score)
    tl.display_all()


if __name__ == "__main__":
    demo()
```

### Interview Talking Points
- **Sorted list vs heap:** Heap gives O(1) top-N but O(log N) rank. Sorted list gives O(log N) both. For leaderboards, sorted list is better.
- **Redis equivalent:** `ZADD`, `ZREVRANGE`, `ZREVRANK` — Redis Sorted Sets are the industry standard for leaderboards.
- **Sharding:** For 100M+ players, shard by score range (0-1000, 1001-2000, etc.). Top queries hit only the top shard.
- **Tie-breaking:** Use timestamp (earlier = higher rank) to break ties consistently.
- **Cache:** Top-100 is almost always the same query. Cache it with TTL, invalidate on score updates.

---

## Summary: Patterns Used Across All Problems

| Problem | Patterns | Key Insight |
|---------|----------|-------------|
| Parking Lot | Singleton, Strategy, State, Factory | Business rules change; isolate them |
| Rate Limiter | Strategy, Decorator, Chain of Responsibility | Algorithms are interchangeable |
| Elevator | State, Observer, Singleton | Behavior changes with state |
| URL Shortener | Singleton, Factory, Hashing | Hash functions for code generation |
| Chat System | Observer, Strategy, Factory | Real-time delivery requires event-driven design |
| Leaderboard | Sorted Container, Cache, Strategy | Data structure choice determines performance |

## Interview Checklist

- [ ] Can explain each pattern and when to use it
- [ ] Can code any of these from scratch in 25-30 minutes
- [ ] Can discuss scalability (10x, 100x, 1000x users)
- [ ] Can identify concurrency issues and solutions
- [ ] Can discuss trade-offs between approaches
- [ ] Can extend the design with new requirements (e.g., add payment to parking lot)
