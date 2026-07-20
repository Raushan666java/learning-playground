# System Design Interview — 5-Step Framework

## Step 1: Requirements (2 min)
```
Functional:
- What should the system do?
- List 3-5 core features

Non-functional:
- Scale (DAU, QPS, storage)
- Latency (p99, real-time?)
- Availability (99.9%? 99.99%?)
- Consistency (strong vs eventual)
```

## Step 2: Estimation (2 min)
```
Daily Active Users: ____
Queries Per Second: ____
Storage per year: ____
Bandwidth: ____

Example: Twitter → 500M DAU, 6K QPS tweet writes, ~2TB/day storage
```

## Step 3: Data Model + API (3 min)
```
Tables / Schemas:
- User(id, name, created_at)
- Tweet(id, user_id, content, created_at)

API:
POST /api/tweet { content }
GET /api/timeline?user_id=X
```

## Step 4: High-Level Design (5 min)
```
Components:
- Load Balancer (NLB/ALB)
- Web Servers (stateless)
- Database (primary + replicas)
- Cache (Redis)
- Queue (Kafka/SQS)
- CDN (CloudFront)
- Storage (S3)

Data Flow:
User → LB → Server → Check Cache → DB → Return
```

## Step 5: Deep Dive (5 min)
```
Pick one bottleneck per round:
- "How do we handle 10x more traffic?"
- "How do we reduce p99 latency?"
- "How do we ensure data consistency?"
- "How do we handle failures?"

Discuss tradeoffs for each solution
```

## Common Design Questions

| System | Key Challenge |
|--------|---------------|
| URL Shortener | Key generation, redirection latency |
| Chat System | Real-time messaging, message ordering |
| News Feed | Fanout-on-write vs fanout-on-read |
| Rate Limiter | Distributed counting, low latency |
| Search Engine | Inverted index, ranking |
| Video Streaming | Chunking, CDN, adaptive bitrate |
| Recommendation | Offline training, online serving |
| Notification | Multi-channel, deduplication, batching |

## Pro Tips

1. **Start with the simplest design** that works, then optimize
2. **Name the tradeoff** explicitly: "This gives us X but costs Y"
3. **Draw the diagram** — boxes for components, arrows for data flow
4. **Calculate numbers** — estimates show you understand scale
5. **Know your databases** — when to use SQL vs NoSQL vs NewSQL
6. **Mention monitoring** — "We'd track QPS, latency p99, error rate"
7. **Discuss failures** — "If DB goes down, we'd failover to replica"
