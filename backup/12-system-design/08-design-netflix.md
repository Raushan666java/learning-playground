# Design Netflix

---

## Learning Objectives

- Design a video streaming platform supporting browse, search, watch, resume, and recommendations
- Understand adaptive bitrate streaming (HLS/DASH) and why segments are 2-6 seconds
- Design the video upload and transcoding pipeline
- Plan CDN strategy: popular content pushed to edge, long-tail from origin
- Build recommendation system with offline batch and online serving
- Handle watch history and resume playback across devices
- Estimate capacity for Netflix-scale (200M+ subscribers)

---

## Functional Requirements

```
1. Browse content catalog (browse, search, filter by genre)
2. Watch video with adaptive quality (360p to 4K)
3. Resume playback from last position (cross-device)
4. Search with autocomplete
5. Personalized recommendations ("Because you watched...")
6. Download for offline viewing
```

## Non-Functional Requirements

```
1. Video start time < 2 seconds (time to first frame)
2. 99.99% availability
3. Smooth playback: no rebuffering (rebuffer rate < 0.1%)
4. Support 200M+ subscribers, 50M concurrent streams
5. Global CDN coverage (content served from edge close to user)
6. Support 4K HDR at 25 Mbps peak bitrate
```

---

## Capacity Estimation

### Viewership

```
Subscribers:              250,000,000
Concurrent streams (peak): 50,000,000
Avg watch time/day:        2 hours
Total watch hours/day:     250M * 2h = 500,000,000 hours
Streams per second:        50M concurrent
```

### Bandwidth

```
Avg bitrate (adaptive):    5 Mbps (mix of qualities)
Peak concurrent:           50M streams * 5 Mbps = 250 Tbps
CDN edge servers handle this: 50K servers * 5 Gbps = 250 Tbps capacity
```

### Storage

```
Content library:           20,000 titles
Each title transcoded to:  7 quality levels (360p..4K)
Each level (2h movie):     ~4 GB (at avg 5 Mbps * 7200s)
Per title:                 7 * 4 GB = 28 GB
Total library:             20,000 * 28 GB = 560 TB (raw video)
With CDN replication:      ~10x = 5.6 PB across all edge locations
```

### API calls

```
Browse/catalog requests:   100M/day = ~1,200 req/s
Search requests:           20M/day = ~230 req/s
Playback start requests:   50M/day = ~580 req/s
Watch events:              50M * (7200s / 30s) = 12B events/day = ~140K events/s
```

---

## Video Pipeline

### Upload and transcoding

```mermaid
flowchart LR
    A[Content Upload] --> B[Original File]
    B --> C[Transcoding Queue]
    C --> D[Transcoder Cluster]
    D --> E[Transcoding Ladder]
    E --> F[Object Storage S3]
    F --> G[CDN Distribution]

    subgraph Transcoding Ladder
        D --> D1[4K 2160p 25Mbps]
        D --> D2[1080p 8Mbps]
        D --> D3[720p 5Mbps]
        D --> D4[480p 2.5Mbps]
        D --> D5[360p 1Mbps]
        D --> D6[Audio only 128kbps]
        D --> D7[Thumbnail sprites]
    end
```

### Transcoding pipeline details

```
1. Upload: Content provider uploads master file (ProRes, DNxHD)
2. Storage: Master stored in S3 ( Glacier for archival)
3. Queue: File pushed to SQS/Kafka transcoding queue
4. Transcoder: AWS Elemental / FFmpeg cluster processes:
   a. Decode master file
   b. Encode to each quality level (H.264/H.265/AV1)
   c. Segment into HLS chunks (2-6 seconds each)
   d. Generate .m3u8 manifest file per quality
   e. Generate thumbnails at regular intervals
   f. Generate subtitle tracks (SRT/WebVTT)
5. Output: Segments + manifests stored in S3
6. CDN: Popular content pre-pushed to CDN edge locations
7. Verification: Automated quality checks (PSNR, VMAF scores)
```

### HLS segment structure

```
my-movie-1080p/
  segment_0001.ts    (2 seconds of video)
  segment_0002.ts    (2 seconds of video)
  ...
  segment_3600.ts    (2 seconds of video)
  master.m3u8        (master playlist)

master.m3u8:
  #EXTM3U
  #EXT-X-STREAM-INF:BANDWIDTH=8000000,RESOLUTION=1920x1080
  1080p/playlist.m3u8
  #EXT-X-STREAM-INF:BANDWIDTH=5000000,RESOLUTION=1280x720
  720p/playlist.m3u8
  #EXT-X-STREAM-INF:BANDWIDTH=2500000,RESOLUTION=854x480
  480p/playlist.m3u8
  #EXT-X-STREAM-INF:BANDWIDTH=1000000,RESOLUTION=640x360
  360p/playlist.m3u8

1080p/playlist.m3u8:
  #EXTM3U
  #EXT-X-TARGETDURATION:4
  #EXTINF:4.0,
  segment_0001.ts
  #EXTINF:4.0,
  segment_0002.ts
  ...
```

---

## Adaptive Bitrate Streaming (ABR)

### Why 2-6 second segments

```
Too short (< 2s):
  - HTTP overhead dominates (each segment is an HTTP GET)
  - Manifest updates too frequent
  - Player buffer too small, rebuffering risk

Too long (> 10s):
  - Slow adaptation to bandwidth changes
  - Latency in live scenarios
  - Initial startup delay

Sweet spot: 2-6 seconds
  - Enough data for smooth playback
  - Fast enough adaptation
  - Manageable number of HTTP requests
  - Standard for HLS (Apple) and DASH (MPEG)
```

### Player quality selection algorithm

```
Player downloads segment, measures throughput:
1. Start at lowest quality (fast startup)
2. After 3 segments, estimate bandwidth:
   bandwidth = sum(last 3 segment sizes) / sum(last 3 download times)
3. Select highest quality where:
   quality_bitrate < bandwidth * 0.8  (20% safety margin)
4. Re-evaluate every 3 segments
5. If download time > segment_duration: drop quality immediately
6. Buffer management: maintain 30-60 seconds of buffer ahead
```

```python
class ABRPlayer:
    def __init__(self):
        self.qualities = [
            {"name": "360p",  "bitrate": 1_000_000},
            {"name": "480p",  "bitrate": 2_500_000},
            {"name": "720p",  "bitrate": 5_000_000},
            {"name": "1080p", "bitrate": 8_000_000},
            {"name": "4K",    "bitrate": 25_000_000},
        ]
        self.segment_history = []
        self.current_quality = 0

    def estimate_bandwidth(self):
        if len(self.segment_history) < 3:
            return self.qualities[0]["bitrate"]
        recent = self.segment_history[-3:]
        total_bytes = sum(s["size"] for s in recent)
        total_time = sum(s["duration"] for s in recent)
        return (total_bytes * 8) / total_time  # bits per second

    def select_quality(self):
        bandwidth = self.estimate_bandwidth()
        safe_bandwidth = bandwidth * 0.8
        best = 0
        for i, q in enumerate(self.qualities):
            if q["bitrate"] <= safe_bandwidth:
                best = i
        self.current_quality = best
        return self.qualities[best]["name"]
```

---

## CDN Strategy

```
Netflix Open Connect (OCDN):
- Custom CDN appliances deployed at ISP locations
- 18,000+ servers across 6,000+ ISP locations
- Each server: 100-200 TB storage, 100+ Gbps bandwidth

Content placement strategy:
1. New content: pushed to all edge locations (pre-positioning)
2. Popular content (top 10%): stays at edge (high cache hit rate)
3. Long-tail content: served from regional origin servers
4. Personalized content (thumbnails, artwork): served from central CDN

Cache hierarchy:
  Edge (ISP) -> Regional (city) -> Origin (S3)

Hit rate targets:
  Edge hit rate: > 90% for popular content
  Regional hit rate: > 99%
  Origin serves < 1% of total traffic
```

### Why push popular content to edge

```
- Popular title (e.g., new Stranger Things season):
  - 10M viewers in first week
  - If served from origin: 10M * 5 Mbps = 50 Tbps from origin
  - If pushed to 18K edge servers: 10M / 18K = 556 streams per edge
  - 556 * 5 Mbps = 2.8 Gbps per edge (easily handled)
- Push eliminates cold-start latency for popular content
```

---

## Content Management Database

### Metadata in Postgres

```sql
CREATE TABLE titles (
    title_id        UUID PRIMARY KEY,
    name            VARCHAR(500) NOT NULL,
    description     TEXT,
    type            VARCHAR(20),  -- 'movie', 'series', 'episode'
    release_year    INT,
    maturity_rating VARCHAR(10),
    duration_minutes INT,
    created_at      TIMESTAMP DEFAULT NOW()
);

CREATE TABLE genres (
    title_id    UUID REFERENCES titles(title_id),
    genre       VARCHAR(50),
    PRIMARY KEY (title_id, genre)
);

CREATE TABLE media_assets (
    asset_id    UUID PRIMARY KEY,
    title_id    UUID REFERENCES titles(title_id),
    quality     VARCHAR(10),  -- '360p', '480p', '720p', '1080p', '4K'
    format      VARCHAR(10),  -- 'h264', 'h265', 'av1'
    codec       VARCHAR(20),
    bitrate     INT,
    storage_url TEXT,
    created_at  TIMESTAMP DEFAULT NOW()
);

CREATE TABLE thumbnails (
    thumb_id    UUID PRIMARY KEY,
    title_id    UUID REFERENCES titles(title_id),
    variant     VARCHAR(20),  -- 'hero', 'logo', 'poster', 'still'
    width       INT,
    height      INT,
    url         TEXT
);

CREATE TABLE subtitles (
    subtitle_id UUID PRIMARY KEY,
    title_id    UUID REFERENCES titles(title_id),
    language    VARCHAR(10),
    format      VARCHAR(10),  -- 'srt', 'webvtt'
    url         TEXT
);
```

### Rights and availability

```sql
CREATE TABLE content_rights (
    right_id    UUID PRIMARY KEY,
    title_id    UUID REFERENCES titles(title_id),
    region      VARCHAR(10),  -- ISO country code
    start_date  DATE,
    end_date    DATE,
    license_type VARCHAR(20)
);

-- Query: is this title available in India?
-- SELECT * FROM content_rights
-- WHERE title_id = ? AND region = 'IN'
-- AND start_date <= CURRENT_DATE AND end_date >= CURRENT_DATE
```

---

## Recommendation System

### Offline pipeline (batch)

```
Data sources:
- Watch history (what user watched, how much, rewatched)
- Ratings (explicit 1-5 stars)
- Browse behavior (what they clicked, time spent on detail page)
- Time of day patterns
- Device type

Pipeline:
1. Spark job runs nightly on full watch history
2. Compute user-item interaction matrix (sparse)
3. Matrix factorization (ALS) to find latent factors
4. Or: train neural collaborative filtering model
5. Generate top-100 recommendations per user
6. Store in Redis: recs:{user_id} = [title_id_1, ..., title_id_100]
7. Online service reads from Redis for instant serving

Architecture:
┌──────────────┐     ┌──────────┐     ┌──────────────┐
│ Kafka        │────▶│ Spark    │────▶│ Redis        │
│ (watch events)│     │ Cluster  │     │ (top-N recs) │
└──────────────┘     └──────────┘     └──────────────┘
                           │
                    ┌──────▼──────┐
                    │ Model Store │
                    │ (S3/MLflow) │
                    └─────────────┘
```

### Online serving

```
When user opens Netflix:
1. API reads recs:{user_id} from Redis (top-100 precomputed)
2. Filters out:
   - Already watched titles (check user history)
   - Content not available in user's region (rights check)
   - Maturity rating below user's preference
3. Personalizes rows:
   - "Because you watched X": filter by similar genre/director
   - "Top 10 in India": region-specific popular titles
   - "New Releases": newest titles weighted by relevance
4. Returns 10-15 rows of 10-20 titles each

Redis structure:
  recs:{user_id}:  SortedSet (score = relevance, member = title_id)
  TTL: 24 hours (refreshed by nightly Spark job)
```

### Content-based similarity

```python
# Simple content-based similarity using title embeddings
def compute_similarity(title_id, all_titles, model):
    """Find similar titles using precomputed embeddings."""
    target_embedding = model.encode(all_titles[title_id]['description'])
    similarities = []
    for other_id, other_title in all_titles.items():
        if other_id == title_id:
            continue
        other_embedding = model.encode(other_title['description'])
        score = cosine_similarity(target_embedding, other_embedding)
        similarities.append((other_id, score))
    similarities.sort(key=lambda x: x[1], reverse=True)
    return similarities[:20]  # top 20 similar titles
```

---

## Search

### Elasticsearch index

```json
{
  "mappings": {
    "properties": {
      "title_id": { "type": "keyword" },
      "name": { "type": "text", "analyzer": "standard" },
      "description": { "type": "text" },
      "genres": { "type": "keyword" },
      "actors": { "type": "keyword" },
      "director": { "type": "keyword" },
      "release_year": { "type": "integer" },
      "maturity_rating": { "type": "keyword" },
      "popularity_score": { "type": "float" }
    }
  }
}
```

### Autocomplete

```
1. User types "strang"
2. Elasticsearch completion suggester returns:
   - "Stranger Things"
   - "Strange Wilderness"
   - "Strangeland"
3. Results ranked by popularity_score (boosted by view count)
4. Debounced: send request after 200ms of no typing
5. Cached in Redis for popular prefixes
```

---

## Watch History and Resume Playback

### Event stream to Kafka

```
Every 30 seconds during playback, client sends heartbeat:

POST /api/v1/watch/heartbeat
{
  "title_id": "t_xyz",
  "position_seconds": 1245,
  "duration_seconds": 5400,
  "quality": "1080p",
  "device": "smart_tv"
}

Events flow:
Client -> API Gateway -> Watch Event Service -> Kafka topic "watch_events"
                                     |
                              ┌──────▼──────┐
                              │ Consumer:    │
                              │ Watch History│
                              └──────┬──────┘
                                     │
                              ┌──────▼──────┐
                              │ Postgres     │
                              │ (resume pos) │
                              └─────────────┘
```

### Resume position storage

```sql
CREATE TABLE watch_positions (
    user_id         UUID,
    title_id        UUID,
    position_seconds INT,
    duration_seconds INT,
    completed       BOOLEAN DEFAULT FALSE,
    last_watched_at TIMESTAMP DEFAULT NOW(),
    PRIMARY KEY (user_id, title_id)
);

-- On playback start:
SELECT position_seconds, duration_seconds
FROM watch_positions
WHERE user_id = ? AND title_id = ?
-- Resume from position_seconds
```

### Cross-device resume

```
1. User watches on phone, reaches 45:00 of a 2:00:00 movie
2. Heartbeat updates watch_positions (position_seconds = 2700)
3. User opens Netflix on TV
4. TV fetches watch_positions for user_id + title_id
5. TV shows: "Resume from 45:00" button
6. Player seeks to 2700 seconds
7. Resume works because HLS/DASH segments are seekable
```

---

## Detailed Design Components

### Content delivery flow

```mermaid
sequenceDiagram
    participant U as User
    participant API as API Gateway
    participant CMS as Content Service
    participant CDN as CDN Edge
    participant Player as Video Player

    U->>API: browse catalog
    API->>CMS: fetch titles (filtered, paginated)
    CMS-->>API: title list with metadata + thumbnails
    API-->>U: catalog response

    U->>API: play title "t_xyz"
    API->>CMS: fetch manifest URL for t_xyz
    CMS-->>API: CDN URL for master.m3u8
    API-->>U: manifest URL

    U->>CDN: GET master.m3u8
    CDN-->>U: master playlist (quality levels)
    U->>CDN: GET 1080p/playlist.m3u8
    CDN-->>U: segment list
    U->>CDN: GET segment_0001.ts
    CDN-->>U: 4s video data

    loop Every 30s
        U->>API: watch heartbeat (position, quality)
        API->>API: update watch_positions
    end
```

### Thumbnail and artwork pipeline

```
- Hero image: wide banner (1920x1080) for browse row
- Poster: vertical (500x750) for detail page
- Still: scene capture for search results
- Logo: transparent title overlay

Generated during transcoding:
1. Extract key frames every 30 seconds
2. Run scene detection (avoid mid-speech frames)
3. Score frames by visual quality (blur, brightness, faces)
4. Select top 10 candidates
5. Human curation selects final artwork
6. Store variants in S3, referenced in thumbnails table
```

### Profile and maturity rating

```
Netflix supports multiple profiles per account:
- Each profile has own watch history, recommendations, ratings
- Maturity rating filter per profile
- Kids profile: only kids-appropriate content

CREATE TABLE profiles (
    profile_id      UUID PRIMARY KEY,
    account_id      UUID REFERENCES accounts(account_id),
    name            VARCHAR(100),
    avatar_url      TEXT,
    maturity_level  VARCHAR(10),  -- 'G', 'PG', 'PG-13', 'R', 'NC-17'
    is_kids_profile BOOLEAN DEFAULT FALSE
);

CREATE TABLE watch_history (
    profile_id      UUID,
    title_id        UUID,
    watched_at      TIMESTAMP,
    watch_duration  INT,  -- seconds watched
    completed       BOOLEAN,
    PRIMARY KEY (profile_id, title_id, watched_at)
);
```

---

## Common Mistakes

```
1. Serving video directly from application servers
   -> Application servers cannot handle 50M concurrent video streams
   -> CDN must serve video; app servers only serve metadata and manifests

2. Transcoding only to one quality level
   -> Users have varying bandwidth (mobile 1 Mbps, fiber 100 Mbps)
   -> Must transcode to 5-7 quality levels for adaptive streaming

3. Long segments (> 10 seconds)
   -> Slow adaptation to bandwidth changes
   -> Longer initial startup delay
   -> Use 2-6 second segments

4. No pre-positioning for popular content
   -> Cold start on edge servers causes 5-10s initial load
   -> Pre-push anticipated popular content to edge before release

5. Synchronous recommendation serving
   -> Computing recommendations on-demand is too slow (ML inference takes 100ms+)
   -> Precompute top-N recommendations offline, serve from Redis cache

6. No resume position persistence
   -> Users must remember where they left off
   -> Store position via periodic heartbeats, not on pause/stop only
   -> If user force-quits app, last heartbeat position is used

7. Ignoring content rights
   -> Showing content not available in user's region leads to frustration
   -> Filter by content_rights table before serving

8. Single transcoding thread
   -> 2 hours of video at 7 quality levels = 14 encoding jobs
   -> Must parallelize across transcoding cluster
```

---

## Interview Questions and Answers

### Q1: How does adaptive bitrate streaming work?

```
Answer:
- Video is pre-transcoded to multiple quality levels (360p..4K)
- Each level is segmented into 2-6 second chunks (.ts files)
- A manifest file (.m3u8) lists all quality levels and segments
- Player downloads segments one at a time
- Player measures download throughput every 3 segments
- Selects highest quality where bitrate < estimated_bandwidth * 0.8
- If bandwidth drops: seamlessly switch to lower quality segment
- If bandwidth increases: switch to higher quality
- User sees quality changes but no rebuffering
```

### Q2: How does Netflix handle 50M concurrent streams?

```
Answer:
- CDN offloads 99%+ of video traffic from origin servers
- 18,000+ Open Connect appliances at ISP locations
- Each edge server: 100+ Gbps, 100-200 TB storage
- Popular content pre-pushed to edge (90%+ cache hit rate)
- Application servers handle only metadata, manifests, watch events
- Application tier: ~1,000 servers behind load balancer
- Database: read replicas for metadata, Redis for session/recommendations
```

### Q3: How do you implement resume playback across devices?

```
Answer:
- Client sends watch heartbeat every 30 seconds during playback
- Heartbeat includes: title_id, position_seconds, device_id
- Heartbeat stored in watch_positions table (upsert on user_id + title_id)
- When user opens another device, fetch watch_positions
- Display "Resume from HH:MM:SS" if position > 0 and not completed
- HLS/DASH segments are seekable: player seeks to saved position
- Edge case: if heartbeat missed (network issue), use last saved position
```

### Q4: How do you design the recommendation system?

```
Answer:
Offline (batch):
- Spark job nightly processes full watch history
- Compute user-item matrix, run matrix factorization or neural CF
- Generate top-100 recommendations per user
- Store in Redis: recs:{user_id} = sorted set of title_ids

Online (serving):
- Fetch top-100 from Redis (< 1ms)
- Filter: remove watched, check region rights, maturity rating
- Personalize rows: "Because you watched X", "Top 10 in India"
- Return 10-15 rows, each with 10-20 titles

Cold start (new user):
- Use popularity-based recommendations (top titles in user's region)
- After 5+ watches, switch to personalized recommendations
```

### Q5: Why use HLS over DASH, or vice versa?

```
Answer:
HLS (HTTP Live Streaming):
- Apple standard, widely supported on iOS/Safari
- Uses .m3u8 playlists and .ts segments
- Native support on Apple devices

DASH (Dynamic Adaptive Streaming over HTTP):
- MPEG standard, more flexible codec support
- Uses .mpd manifests and .mp4 segments
- Better for non-Apple ecosystems

Netflix uses both:
- HLS for Apple devices
- DASH for Android, smart TVs, browsers
- Common streaming library abstracts the difference
- Both use same transcoding ladder, just different manifest formats
```

### Q6: How do you handle CDN cache misses for long-tail content?

```
Answer:
- Long-tail content (< 1% of views) not pre-pushed to edge
- On first request, edge server fetches from regional origin
- Regional origin fetches from S3 if not cached
- Segments cached at edge after first request (LRU eviction)
- If title becomes popular (spike in requests), trigger pre-positioning
- Origin server uses SSD cache for hot segments (reduces S3 GET latency)
- Total cold-start latency: 2-5 seconds (acceptable for long-tail)
```

### Q7: How do you estimate CDN capacity needed?

```
Answer:
- 50M concurrent streams, avg 5 Mbps = 250 Tbps total bandwidth
- 18,000 edge servers: 250 Tbps / 18,000 = ~14 Mbps per server
- Each server has 100+ Gbps capacity
- Utilization: 14 Mbps / 100 Gbps = 0.014% (well within capacity)
- Storage: 560 TB library * 18,000 servers = need replication factor
- Actually: each server stores subset (popular content), not full library
- Hot content replicated to all edges, cold content only at regional
```

### Q8: How do you handle video upload from content providers?

```
Answer:
- Content providers use secure upload portal (presigned S3 URLs)
- Master file uploaded to S3 (encrypted at rest)
- S3 event triggers transcoding pipeline
- Transcoding queue (SQS/Kafka) buffers jobs
- Transcoder cluster processes in parallel (7 quality levels)
- Output segments stored in S3
- Quality verification: automated VMAF/PSNR scoring
- Human review for flagged quality issues
- CDN pre-positioning triggered for new releases
- Total pipeline time: 2-4 hours for a 2-hour movie
```

### Q9: How do you handle live streaming (not just VOD)?

```
Answer:
- Live uses same CDN infrastructure but different pipeline
- Source: RTMP/SRT feed from event location
- Ingest server: receives feed, encodes to adaptive bitrate
- Segments generated in real-time (2-6 second segments)
- HLS/DASH manifest updated continuously
- Low-latency HLS (LL-HLS): 2-4 second latency (vs 30s standard)
- DVR functionality: buffer last N minutes for "rewind"
- Challenge: CDN cache invalidation for live manifests (must bypass cache)
```

### Q10: How do you reduce startup latency (time to first frame)?

```
Answer:
- Pre-fetch: on hover over title, preload first 2 segments
- Manifest pre-fetch: cache manifest in client memory
- DNS prefetch: resolve CDN domain before playback
- Segment size: first segment can be smaller (1-2 seconds)
- CDN: ensure first segments are in edge cache (pre-positioned)
- Client: start playback at lowest quality (fastest download)
- Target: < 2 seconds time to first frame
- Measurement: p50 < 1.5s, p99 < 3s
```

---

## Exercises

```
1. Design the transcoding pipeline:
   - Input: 2-hour master file (50 GB)
   - Output: 7 quality levels, HLS segments
   - Estimate total processing time and storage

2. Implement ABR player logic in Python:
   - Simulate bandwidth fluctuations
   - Track segment download times
   - Select quality based on estimated bandwidth

3. Design the recommendation system data pipeline:
   - Kafka topic: watch_events
   - Spark job: compute user-item matrix nightly
   - Redis: store top-100 per user
   - API: serve personalized recommendations

4. Calculate CDN requirements:
   - 100M subscribers, 2 hours avg watch time
   - Average bitrate 5 Mbps
   - Estimate: total bandwidth, edge servers needed, storage per server

5. Design watch history resume:
   - Heartbeat every 30 seconds
   - Storage schema for resume positions
   - Cross-device resume flow
```

---

## Summary

```
Netflix is a content delivery platform built on:
- HLS/DASH adaptive bitrate streaming with 2-6 second segments
- Video transcoding pipeline: master -> 7 quality levels -> HLS segments
- CDN-first architecture: 18,000+ edge servers, 90%+ cache hit rate
- Popular content pre-pushed to edge, long-tail served from regional origin
- Offline recommendation pipeline (Spark) -> online serving (Redis)
- Watch history via Kafka event stream -> Postgres resume positions
- Content metadata in Postgres, search in Elasticsearch
- Cross-device resume via heartbeat-based position persistence

Key insight: Netflix's core innovation is treating CDN as the primary
delivery mechanism, not a cache layer. The application tier handles
metadata and personalization while the CDN handles the heavy lifting
of video delivery. This separation allows each tier to scale independently.
```

---

## Next

Continue to `09-design-instagram.md` to learn how to design a photo
sharing platform with feed generation, fan-out strategies, and
media processing pipelines.
