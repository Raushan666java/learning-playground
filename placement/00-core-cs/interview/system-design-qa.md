# System Design Interview Q&A (Bonus)

## Q1: How would you design a URL shortener like TinyURL?
**A**: Core: generate unique short keys (base62 encoding of auto-increment ID or hash). Store key→URL mapping in a key-value store (Redis/Cassandra) for fast reads. Handle 10K+ writes/sec with a distributed ID generator (Snowflake). Redirect with HTTP 301.

## Q2: Design a real-time chat system like WhatsApp
**A**: WebSocket for persistent connections. Message queue (Kafka/RabbitMQ) for async delivery. Store messages in Cassandra (write-optimized). Group chats: fan-out on write for small groups, fan-out on read for large groups. Presence via heartbeat.

## Q3: How would you design a news feed system?
**A**: Two approaches: fan-out on write (pre-compute feeds for active users, store in Redis list) — fast reads but high write cost for celebrities. Fan-out on read (compute feed on request) — flexible but higher read latency. Hybrid: celebrities use fan-out on read.

## Q4: Design a rate limiter (e.g., for API gateway)
**A**: Token bucket or sliding window algorithm. Use Redis with TTL per key (user ID, IP, API key). Distributed: use Redis cluster + Lua scripts for atomic increments. Return 429 with Retry-After header. Configurable limits per tier.

## Q5: How would you design a search autocomplete system?
**A**: Trie data structure stored in memory (replicated across servers). Top-K suggestions: each trie node stores top 10 searches. Update asynchronously with MapReduce jobs. Return top 5 matches. Use CDN for edge caching of popular queries.

## Q6: Design a video streaming platform (YouTube-like)
**A**: Upload: chunk video, store in object storage (S3), transcoding pipeline (lambda + FFmpeg) generates multiple resolutions. Serving: CDN edge caches popular videos, adaptive bitrate streaming (HLS/DASH). Metadata in SQL DB, recommendations via ML.

## Q7: How would you design a recommendation system?
**A**: Two phases: offline training (collaborative filtering, matrix factorization, or neural embeddings) and online serving (pre-computed top-K per user in Redis). Handle cold start with popularity-based fallback. A/B test new models against baseline.

## Q8: Design a distributed key-value store (like DynamoDB)
**A**: Consistent hashing for data distribution. Replication factor = 3 (Quorum: R + W > N). Vector clocks for conflict resolution. Gossip protocol for membership. Merkle trees for anti-entropy. CAP tradeoff: prefer availability and partition tolerance.

## Q9: How would you design a notification system?
**A**: Notification service → rate limiter → template engine → channel dispatcher (email, SMS, push, in-app). Use message queue for async processing. Deduplicate by ID. Batch sends for non-urgent notifications. Track delivery status with retry logic.

## Q10: Design a web crawler for a search engine
**A**: URL frontier (priority queue with politeness) → fetcher (distributed workers) → parser → dedup (Bloom filter) → content storage. Handle robots.txt, rate limiting per domain. Store metadata in HBase. Re-crawl based on change frequency.

## Practice Checklist
- [ ] Can design URL shortener with diagrams
- [ ] Can design chat system with WebSocket architecture
- [ ] Can design news feed with fan-out tradeoffs
- [ ] Can design rate limiter with Redis
- [ ] Can design search autocomplete with trie
