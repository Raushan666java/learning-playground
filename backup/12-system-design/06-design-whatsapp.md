# Design WhatsApp

---

## Learning Objectives

- Design a messaging system that supports 1:1 chats, group chats, delivery receipts, read receipts, and online presence
- Estimate capacity for a WhatsApp-scale system (hundreds of millions of daily active users)
- Choose the right database for write-heavy workloads (Cassandra over Postgres)
- Design a WebSocket gateway with connection management, heartbeats, and reconnection
- Understand fan-out strategies for group messages
- Model media upload/download via object storage and CDN
- Handle message ordering, at-least-once delivery, and idempotency

---

## Functional Requirements

```
1. One-to-one messaging (text, images, video, documents)
2. Group messaging (up to 1024 members)
3. Message delivery receipts (sent, delivered, read)
4. Online/last-seen presence
5. Media sharing with download capability
6. Message history accessible on new device login
```

## Non-Functional Requirements

```
1. Low latency: messages delivered in < 100ms for online users
2. Availability: 99.99% uptime (messages are the product)
3. At-least-once delivery with deduplication
4. Strong consistency for message ordering within a conversation
5. Support 500M daily active users
6. End-to-end encryption (E2E) as a design consideration
```

---

## Capacity Estimation

### Back-of-the-envelope math

```
DAU:                    500,000,000
Messages per user/day:  40
Total messages/day:     500M * 40 = 20,000,000,000 (20B)
Messages/sec:           20B / 86400 = ~231,500 msg/s
Peak msg/sec (3x):     ~700,000 msg/s
```

### Storage per day (text messages only)

```
Avg message size:       100 bytes
Day:                    20B * 100 bytes = 2 TB/day (text only)
Year:                   2 TB * 365 = ~730 TB/year
Media (10x text):       ~20 TB/day
```

### Bandwidth

```
Inbound (upload):   20B * 100 bytes = 2 TB/s avg
Outbound (download): varies, assume 5 TB/s with media CDN offload
```

### Connection count

```
500M DAU, peak 20% concurrent = 100M WebSocket connections
Per server: 50K connections (tuned)
Gateway servers needed: 100M / 50K = 2,000 gateway instances
```

---

## API Design

### REST APIs (onboarding, media, profile)

```
POST   /api/v1/users/register
POST   /api/v1/users/login
GET    /api/v1/users/{userId}/profile
PUT    /api/v1/users/{userId}/profile

POST   /api/v1/media/upload          (returns presigned URL)
GET    /api/v1/media/{mediaId}
GET    /api/v1/media/{mediaId}/download

POST   /api/v1/groups                (create group)
GET    /api/v1/groups/{groupId}
PUT    /api/v1/groups/{groupId}/members
DELETE /api/v1/groups/{groupId}/members/{userId}
```

### WebSocket Frames (realtime messaging)

```json
// Client sends
{
  "type": "message",
  "msg_id": "uuid-v4",
  "chat_id": "c_abc123",
  "content": "Hello!",
  "media": null,
  "timestamp": 1694000000000
}

// Server acknowledges
{
  "type": "ack",
  "msg_id": "uuid-v4",
  "server_ts": 1694000000050
}

// Server delivers to recipient
{
  "type": "message",
  "msg_id": "uuid-v4",
  "sender_id": "u_sender",
  "chat_id": "c_abc123",
  "content": "Hello!",
  "server_ts": 1694000000050
}

// Receipts
{
  "type": "receipt",
  "msg_id": "uuid-v4",
  "receipt_type": "delivered"
}
```

---

## Database Design

### Why Cassandra over Postgres

```
WhatsApp workload characteristics:
- Write-heavy (every message is a write)
- Read pattern: fetch recent messages for a chat (time-range scan)
- No complex joins needed
- Data is naturally partitioned by chat_id
- High write throughput matters more than complex queries

Cassandra advantages:
- Log-structured storage (append-only, no random writes)
- Linear write throughput scaling
- Built-in partitioning by partition key
- Tunable consistency (ONE for reads, QUORUM for writes)
- Time-series friendly (clustering keys for time ordering)
```

### Messages table (Cassandra)

```sql
CREATE TABLE messages (
    chat_id     UUID,
    message_id  TIMEUUID,     -- time-ordered unique ID
    sender_id   UUID,
    content     TEXT,
    media_id    UUID,
    message_type TEXT,         -- 'text', 'image', 'video', 'document'
    created_at  TIMESTAMP,
    PRIMARY KEY (chat_id, message_id)
) WITH CLUSTERING ORDER BY (message_id DESC);

-- Query: get last 50 messages in a chat
-- SELECT * FROM messages WHERE chat_id = ? LIMIT 50
```

### Per-user inbox (for offline delivery)

```sql
CREATE TABLE user_inbox (
    user_id     UUID,
    chat_id     UUID,
    message_id  TIMEUUID,
    content     TEXT,
    sender_id   UUID,
    created_at  TIMESTAMP,
    is_read     BOOLEAN,
    PRIMARY KEY (user_id, created_at, message_id)
) WITH CLUSTERING ORDER BY (created_at DESC);

-- When a user comes online, query their inbox for undelivered messages
```

### Groups table (Postgres for relational queries)

```sql
CREATE TABLE groups (
    group_id    UUID PRIMARY KEY,
    name        VARCHAR(255),
    description TEXT,
    admin_id    UUID,
    max_members INT DEFAULT 1024,
    created_at  TIMESTAMP
);

CREATE TABLE group_members (
    group_id    UUID,
    user_id     UUID,
    role        VARCHAR(20),  -- 'admin', 'member'
    joined_at   TIMESTAMP,
    PRIMARY KEY (group_id, user_id)
);

CREATE TABLE group_messages (
    group_id    UUID,
    message_id  TIMEUUID,
    sender_id   UUID,
    content     TEXT,
    media_id    UUID,
    created_at  TIMESTAMP,
    PRIMARY KEY (group_id, message_id)
) WITH CLUSTERING ORDER BY (message_id DESC);
```

---

## High-Level Architecture

```
┌──────────┐     ┌─────────────────┐     ┌──────────────────┐
│  Client   │────▶│  Load Balancer  │────▶│  WebSocket       │
│ (Phone)   │     │  (L4 / L7)     │     │  Gateway Cluster │
└──────────┘     └─────────────────┘     └────────┬─────────┘
                                                   │
                           ┌───────────────────────┼────────────────┐
                           │                       │                │
                    ┌──────▼──────┐      ┌────────▼────────┐ ┌─────▼──────┐
                    │  Message    │      │  Presence        │ │  Media     │
                    │  Service    │      │  Service         │ │  Service   │
                    └──────┬──────┘      └────────┬────────┘ └─────┬──────┘
                           │                       │                │
                    ┌──────▼──────┐      ┌────────▼────────┐ ┌─────▼──────┐
                    │  Cassandra  │      │  Redis           │ │  S3/CDN    │
                    │  Cluster    │      │  (presence)      │ │  (media)   │
                    └─────────────┘      └─────────────────┘ └────────────┘
```

---

## WebSocket Gateway Design

### Connection lifecycle

```
1. Client connects via WSS (WebSocket Secure) to LB
2. LB routes to a gateway instance (consistent hashing on user_id)
3. Gateway authenticates JWT, registers user_id -> connection mapping
4. Gateway stores mapping in Redis: user_id -> {gateway_id, connected_at}
5. Heartbeat: client pings every 30s, server pongs
6. If no pong in 60s, gateway closes connection
7. On reconnect, client sends last_msg_id for catch-up
```

### Gateway connection map

```python
class GatewayServer:
    def __init__(self):
        self.connections: dict[str, WebSocket] = {}  # user_id -> ws
        self.redis = RedisClient()

    async def on_connect(self, ws: WebSocket, user_id: str):
        self.connections[user_id] = ws
        await self.redis.hset("online_users", user_id, self.server_id)
        await self.redis.set(f"presence:{user_id}", "online", ex=90)

    async def on_disconnect(self, user_id: str):
        self.connections.pop(user_id, None)
        await self.redis.hdel("online_users", user_id)
        last_seen = int(time.time())
        await self.redis.set(f"presence:{user_id}", str(last_seen), ex=86400)

    async def on_message(self, user_id: str, payload: dict):
        msg_id = payload["msg_id"]
        chat_id = payload["chat_id"]

        # Idempotency check
        if await self.redis.sismember("processed_msgs", msg_id):
            await ws.send_json({"type": "ack", "msg_id": msg_id})
            return

        # Persist message
        await self.message_service.save(payload)
        await self.redis.sadd("processed_msgs", msg_id)
        await self.redis.expire("processed_msgs", 86400)

        # Deliver to recipient(s)
        recipients = await self.chat_service.get_recipients(chat_id, exclude=user_id)
        for recipient_id in recipients:
            await self.deliver_to_user(recipient_id, payload)

        # Ack to sender
        await ws.send_json({"type": "ack", "msg_id": msg_id})

    async def deliver_to_user(self, user_id: str, payload: dict):
        if user_id in self.connections:
            ws = self.connections[user_id]
            await ws.send_json(payload)
        else:
            # User on another gateway or offline
            target_gateway = await self.redis.hget("online_users", user_id)
            if target_gateway:
                await self.inter_gateway_send(target_gateway, user_id, payload)
            else:
                await self.message_service.save_to_inbox(user_id, payload)
```

### Heartbeat mechanism

```
Client                    Gateway
  │                          │
  │──── ping (30s) ─────────▶│
  │◀─── pong ────────────────│
  │                          │
  │  (if no pong in 60s)     │
  │         ─ ─ ─ ─ ─ ─ ─ ─│──▶ close connection
  │                          │
  │──── reconnect ──────────▶│
  │     (with last_msg_id)   │
  │◀─── missed messages ────│
```

---

## Message Flow

```mermaid
sequenceDiagram
    participant A as Alice
    participant GW as Gateway
    participant MS as Message Service
    participant DB as Cassandra
    participant GWB as Bob's Gateway
    participant B as Bob

    A->>GW: send message (msg_id, chat_id, content)
    GW->>MS: persist message
    MS->>DB: INSERT INTO messages
    GW->>GW: idempotency check (Redis)
    GW->>A: ack (msg_id, server_ts)
    GW->>GWB: inter-gateway delivery
    GWB->>B: deliver message
    B->>GWB: receipt (delivered)
    GWB->>GW: relay receipt
    GW->>A: receipt (delivered)
```

### Message ordering

```
Within a single chat, ordering is guaranteed by:
1. Message ID is a TimeUUID (time-ordered UUID v7 or similar)
2. Server assigns server_ts on persist (client timestamp is advisory only)
3. Cassandra stores messages sorted by message_id DESC
4. Client receives messages and sorts by server_ts

For group messages:
- Single-writer per chat is NOT possible (multiple senders)
- Use server-assigned sequence number per chat_id
- Optimistic concurrency: append with CAS on last_sequence
```

---

## Fan-out for Group Messages

### Fan-out on write (push model)

```
When a group has N members:
1. Sender sends message to group
2. Service writes message once to group_messages table
3. Service writes a copy to each member's inbox (N writes)

Pros: Reads are fast (inbox is pre-populated)
Cons: Write amplification: a 500-member group = 501 writes per message
```

### Fan-out on read (pull model)

```
When a group has N members:
1. Sender sends message to group
2. Service writes message once to group_messages table
3. On read, client fetches group_messages and merges with local

Pros: No write amplification
Cons: Read latency for large groups, client must track "last seen"
```

### Hybrid strategy (recommended)

```
Small groups (< 256 members):
  -> Fan-out on write (write amplification is bounded)
  -> Each member gets an inbox entry

Large groups (256 - 1024 members):
  -> Fan-out on read (push would be 1025 writes)
  -> Clients pull from group_messages directly

WhatsApp uses a hybrid:
  - Small groups: push to all members
  - Broadcast lists: pull model
  - Large communities: pull with notification push
```

---

## Media Handling

```
1. Client requests upload URL from media service
2. Media service generates presigned S3 URL (valid 5 min)
3. Client uploads directly to S3 (no gateway involvement)
4. S3 triggers Lambda/webhook on upload complete
5. Lambda resizes/generates thumbnails (for images)
6. Media ID returned to client, included in message
7. Recipient downloads via presigned CDN URL

Architecture:
┌────────┐    presigned URL    ┌──────┐
│ Client  │───────────────────▶│ S3   │
│         │◀───────────────────│      │
│         │    upload direct   └──┬───┘
└────────┘                       │
                                 ▼
                          ┌──────────────┐
                          │ Lambda       │
                          │ (thumbnail)  │
                          └──────────────┘
                                 │
                          ┌──────▼───────┐
                          │ CDN (CloudFront) │
                          └──────────────┘
```

### Why presigned URLs

```
- Gateway servers stay out of the data path for large uploads
- Upload goes directly to object storage (S3)
- No gateway memory/cpu wasted on file transfer
- CDN serves downloads (reduces S3 egress costs)
- Presigned URLs expire (security)
```

---

## Online Presence

```
Presence uses Redis with TTL-based heartbeats:

1. Client sends presence_update every 30s
2. Gateway sets Redis key: presence:{user_id} = "online" (TTL 90s)
3. If key expires, user is considered offline
4. Last-seen stored as: last_seen:{user_id} = timestamp

Querying presence:
- For 1:1 chat: check presence:{other_user_id} (O(1) Redis GET)
- For group chat: MGET presence:{user1}, presence:{user2}, ... (batch)
- Large groups: cache presence map, refresh every 30s

Last seen display:
- If presence key exists: "online"
- Else: fetch last_seen:{user_id} and display relative time
```

---

## Message Sync (Multi-device)

```
When a user logs in on a new device:

1. Client sends last_msg_id it has
2. Server queries: SELECT * FROM messages WHERE chat_id = ? AND message_id > ?
3. Returns all messages since last_msg_id
4. For multiple chats: sync in priority order (most active first)

Encryption keys:
- E2E encryption uses Signal Protocol
- Each device has its own key pair
- Message encrypted per-device (sender encrypts N copies for N devices)
- Key exchange happens via key distribution service
```

---

## Detailed Design Components

### Message queue for reliability

```
When gateway cannot reach recipient's gateway:
1. Message persists in user_inbox (Cassandra)
2. Optionally push to Kafka topic: pending_delivery
3. Consumer process retries delivery on recipient reconnect
4. Deduplication via message_id (idempotent)
```

### Read receipts flow

```
Bob reads message ->
1. Bob's client sends receipt: {msg_id, type: "read"}
2. Bob's gateway updates: mark message as read in DB
3. Bob's gateway forwards receipt to Alice's gateway
4. Alice sees "read" indicator (blue ticks)

Receipt storage:
CREATE TABLE read_receipts (
    chat_id     UUID,
    user_id     UUID,
    last_read_msg_id TIMEUUID,
    last_read_at TIMESTAMP,
    PRIMARY KEY (chat_id, user_id)
);
```

---

## Common Mistakes

```
1. Using Postgres for message storage
   -> Postgres B-tree indexes cause write amplification
   -> Cassandra's LSM-tree is optimized for append-heavy workloads

2. Polling for new messages instead of WebSocket push
   -> Polling wastes bandwidth and adds latency
   -> WebSocket provides true push with < 50ms delivery

3. No idempotency on message send
   -> Network retries can cause duplicate messages
   -> Always use client-generated msg_id with server-side dedup

4. Storing media in the database as BLOBs
   -> Database snapshots/replication become slow
   -> Use object storage (S3) and store only the reference

5. Synchronous fan-out for large groups
   -> 1000-member group: 1000 synchronous writes block the sender
   -> Use async fan-out with a queue

6. Client timestamp for ordering
   -> Client clocks are unreliable (NTP drift, timezone issues)
   -> Always use server-assigned timestamps

7. No reconnection strategy
   -> Clients must reconnect with last_msg_id for catch-up
   -> Without this, users miss messages during disconnects

8. Ignoring backpressure
   -> Gateway accepting unlimited connections leads to OOM
   -> Set max connections per server, shed load to other servers
```

---

## Interview Questions and Answers

### Q1: How do you guarantee message ordering in a chat?

```
Answer:
- Each message gets a server-assigned monotonically increasing sequence number per chat_id
- Use TimeUUID as message_id (time-ordered, unique)
- Cassandra clusters by message_id DESC, so range scan returns ordered results
- Client sorts by server_ts before rendering
- For group chats, single-writer-per-chat is not possible, so use optimistic concurrency
  on a per-chat sequence counter stored in Cassandra
```

### Q2: How do you handle a user being online on multiple devices?

```
Answer:
- Each device establishes its own WebSocket connection
- Gateway maps user_id -> [device1_gw, device2_gw, ...] in Redis
- On message delivery, fan out to all connected devices
- E2E encryption: encrypt message per-device (each device has unique key pair)
- Read receipts: if any device marks as read, update globally
```

### Q3: What happens when a gateway server crashes?

```
Answer:
- Heartbeat failure: clients detect no pong within 60s
- Clients reconnect to a different gateway (LB handles routing)
- Redis presence key expires after 90s (user appears offline briefly)
- Pending messages in user_inbox are delivered on reconnect
- Kafka consumer retries any in-flight deliveries
```

### Q4: How do you design group message fan-out for a group with 100K members?

```
Answer:
- Do NOT fan-out on write for 100K members (write amplification is unacceptable)
- Use fan-out on read: message stored once in group_messages table
- Clients poll or long-poll for new messages
- Send a push notification to all members (separate from message delivery)
- Use a notification service that batches and throttles push notifications
- For small groups (<256): fan-out on write is acceptable
```

### Q5: How do you handle message deduplication?

```
Answer:
- Client generates UUID v4 as msg_id before sending
- Server checks Redis SET "processed_msgs" for msg_id (O(1) lookup)
- If exists: return ack without re-persisting (idempotent)
- If not exists: persist, add to SET with 24h TTL
- For Cassandra: INSERT is idempotent (upsert semantics), so duplicate writes are safe
  but redundant
- End-to-end: client deduplicates by msg_id before rendering
```

### Q6: Explain the trade-off between fan-out on write vs read for groups

```
Answer:
Fan-out on write:
  Pros: Read is fast (inbox pre-populated), offline delivery built-in
  Cons: Write amplification (N writes per message for N members), storage overhead

Fan-out on read:
  Pros: Write is O(1), storage efficient
  Cons: Read latency increases, must handle "catch-up" for offline users

Hybrid (WhatsApp approach):
  Small groups (<256): fan-out on write
  Large groups: fan-out on read with push notifications
  This balances write amplification against read latency
```

### Q7: How would you design E2E encryption at scale?

```
Answer:
- Use Signal Protocol (Double Ratchet + X3DH key agreement)
- Each device generates key pair; public keys registered with key server
- Sender fetches recipient's public keys, encrypts per-device
- Server cannot read message content (zero-knowledge)
- Key rotation on device addition/removal
- Trade-off: server cannot do spam filtering or content moderation
  -> Acceptable for WhatsApp's privacy model
```

### Q8: How do you handle message delivery to offline users?

```
Answer:
1. When message arrives and recipient is offline, write to user_inbox table
2. Mark delivery status as "pending"
3. When user reconnects, gateway queries user_inbox for pending messages
4. Deliver in order, then mark as "delivered"
5. User_inbox has TTL (30 days); undelivered messages deleted after expiry
6. For push notifications: send APNs/FCM notification with message preview
```

### Q9: How do you scale the WebSocket gateway tier?

```
Answer:
- Each gateway server handles ~50K connections (tuned with epoll/kqueue)
- 100M concurrent connections = 2,000 gateway servers
- Load balancer uses consistent hashing on user_id for sticky routing
- Gateway servers are stateless except in-memory connection map
- Connection map replicated in Redis (gateway_id -> user_ids)
- Auto-scaling based on connection count and CPU
- Graceful shutdown: stop accepting new connections, drain existing ones
```

### Q10: How do you ensure at-least-once delivery?

```
Answer:
- Client sends message, waits for ack
- If no ack within timeout, client retries with same msg_id
- Server uses msg_id for idempotency (dedup via Redis SET)
- Gateway retries delivery to recipient if no ack
- Kafka for durable pending-delivery queue
- End-to-end: message either delivered or client sees "pending" status
- At-most-once is also acceptable for some features (presence updates)
```

---

## Exercises

```
1. Implement the WebSocket gateway in Python/FastAPI:
   - Connection management with Redis presence
   - Heartbeat ping/pong every 30s
   - Message relay between two connected users

2. Design the Cassandra schema for:
   - Messages (partitioned by chat_id, clustered by time)
   - User inbox (partitioned by user_id)
   - Group membership (partitioned by group_id)

3. Write a fan-out worker that:
   - Consumes from Kafka topic "new_messages"
   - For small groups: writes to each member's inbox
   - For large groups: skips fan-out, sends push notification only

4. Implement idempotency check:
   - Redis SET for msg_id with 24h TTL
   - Server rejects duplicate messages with ack

5. Estimate capacity for 1B daily active users:
   - Messages per day, storage per year, gateway servers needed
```

---

## Summary

```
WhatsApp is a write-heavy messaging system built on:
- WebSocket gateway for real-time bidirectional communication
- Cassandra for write-optimized message storage (time-series friendly)
- Redis for presence, idempotency, and connection mapping
- Object storage (S3) + CDN for media uploads and downloads
- Hybrid fan-out: push for small groups, pull for large groups
- Server-assigned timestamps for message ordering (not client clocks)
- Idempotent message delivery with client-generated UUIDs
- Presigned URLs to keep large uploads off gateway servers

Key insight: WhatsApp's architecture is optimized for writes because
every message is a write, and read patterns are predictable (recent
messages in active chats). Cassandra's LSM-tree storage engine and
partition-by-chat design match this workload perfectly.
```

---

## Next

Continue to `07-design-uber.md` to learn how to design a ride-hailing
system with geospatial indexing, real-time location tracking, and
driver matching algorithms.
