# 07 — System Design (12 chapters)

## The Framework

```
1. Requirements (functional + non-functional)
2. Estimation (traffic, storage, bandwidth)
3. Data Model + API Design
4. High-Level Design (components, data flow)
5. Deep Dive (bottlenecks, tradeoffs)
```

## Key Concepts

| Concept | Summary |
|---------|---------|
| Load Balancer | Distribute traffic across servers |
| Caching | Redis/Memcached, cache-aside, write-through |
| Database Sharding | Horizontal partitioning by key |
| CAP Theorem | Choose 2 of 3: Consistency, Availability, Partition Tolerance |
| Message Queue | Kafka/RabbitMQ for async processing |
| CDN | Serve static assets from edge locations |

## Practice Case Studies

| File | System |
|------|--------|
| `practice/url-shortener.py` | Design TinyURL |
| `practice/chat-system.py` | Design WhatsApp |
| `practice/ai-platform.py` | Design ChatGPT-like system |

## Interview Format

```powershell
cd placement/07-system-design/interview
cat framework.md   # Step-by-step interview template
```
