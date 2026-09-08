# High-Level Design (HLD)

---

## Learning Objectives
- Understand HLD concepts
- Learn to design scalable systems
- Master common HLD patterns

---

## What is HLD?

```
HLD = Architecture of the system

Focus on:
- Components and their interaction
- Data flow
- Scalability
- High availability
- Fault tolerance
```

---

## Key Concepts

### 1. Load Balancer
```
Distribute traffic across servers

Types:
- Round Robin
- Least Connections
- IP Hash
- Layer 7 (HTTP) vs Layer 4 (TCP)

Tools: Nginx, HAProxy, AWS ALB
```

### 2. Caching
```
Store frequent data in memory

Levels:
- Browser cache
- CDN cache
- Application cache (Redis)
- Database cache

Tools: Redis, Memcached
```

### 3. Database
```
SQL: Structured data, ACID
NoSQL: Flexible schema, scalable

Sharding: Split data across servers
Replication: Copy data for redundancy
```

### 4. Message Queue
```
Asynchronous communication between services

Use: Decouple services, handle traffic spikes

Tools: Kafka, RabbitMQ, SQS
```

### 5. CDN
```
Content Delivery Network

Serve static content from nearest location

Tools: CloudFront, Cloudflare, Akamai
```

---

## Common Architecture Patterns

### Monolith vs Microservices
```
Monolith:
- Single codebase
- Simple deployment
- Hard to scale

Microservices:
- Multiple services
- Independent deployment
- Complex but scalable
```

### Event-Driven Architecture
```
Services communicate via events

Producers → Message Queue → Consumers

Benefits:
- Loose coupling
- Scalable
- Fault tolerant
```

---

## Design Template

### Step 1: Requirements
```
- Functional requirements
- Non-functional requirements
- Scale estimation
```

### Step 2: API Design
```
- REST endpoints
- Request/Response format
- Authentication
```

### Step 3: Database Design
```
- Schema
- Relationships
- Indexing strategy
```

### Step 4: High-Level Design
```
- Components diagram
- Data flow
- Load balancer placement
```

### Step 5: Detailed Design
```
- Algorithm
- Data structures
- Caching strategy
```

### Step 6: Scalability
```
- Horizontal scaling
- Database sharding
- CDN usage
```

---

## Interview Questions

### Q1: Monolith vs Microservices?
**Answer:** Start with monolith, migrate to microservices when team/scale demands.

### Q2: When to use message queue?
**Answer:** Async operations, decoupling services, handling traffic spikes.

### Q3: How to handle 1M concurrent users?
**Answer:** Load balancer + horizontal scaling + caching + CDN + database sharding.

### Q4: SQL vs NoSQL?
**Answer:** SQL for structured data, ACID. NoSQL for flexible schema, high scale.

### Q5: What is CAP theorem?
**Answer:** Consistency, Availability, Partition tolerance — can only have 2 of 3 (in a distributed system, P is a given, so choose between C and A).

### Q6: What is the difference between horizontal and vertical scaling?
**Answer:** Vertical = add CPU/RAM to one machine (simpler, has hardware limit). Horizontal = add more machines behind a load balancer (scalable, but complex with state/shards).

### Q7: When is sharding a good idea?
**Answer:** When a single DB can't handle write/read volume. Split by a shard key (e.g., user_id hash). Adds complexity (cross-shard queries, rebalancing).

### Q8: What are the caching strategies (cache-aside, write-through, write-behind)?
**Answer:** Cache-aside: read cache → miss → read DB → populate cache (most common). Write-through: write cache + DB together. Write-behind: write cache, async flush to DB.

### Q9: What is the difference between SQL scaling and NoSQL?
**Answer:** SQL often scales via read replicas + vertical; writing horizontally is harder (sharding breaks joins/transactions). NoSQL is designed for horizontal scale and partition tolerance.

### Q10: How would you design a URL shortener / newsfeed / rate limiter?
**Answer:** Follow the template: estimate traffic, choose storage (hash for URLs), caching layer, load balancers, async workers for feed generation, token bucket for rate limiting.

---

## Design Interview Framework (Step-by-Step)

```
1. CLARIFY (2 min)
   - Functional + non-functional requirements
   - What are the key use cases?

2. ESTIMATE (3 min)
   - DAU, QPS, storage, bandwidth
   - e.g., 10M DAU, 100 QPS spike = need caching + LB

3. API DESIGN (3 min)
   - REST/gRPC endpoints, request/response
   - Auth, pagination, idempotency keys

4. DATA MODEL (5 min)
   - SQL vs NoSQL
   - Schema, indexes, sharding strategy

5. HIGH-LEVEL ARCHITECTURE (10 min)
   - Draw components: Client → LB → Services → DB/Cache
   - Add CDN, message queue where async

6. DEEP DIVE (10 min)
   - Pick 1-2 areas to optimize (caching, consistency)
   - Discuss trade-offs

7. WRAP UP (2 min)
   - Failure scenarios, monitoring, follow-ups
```

---

## Common HLD Interview Topics

```
Classic Problems:
1. Design URL shortener
2. Design rate limiter
3. Design newsfeed (Twitter/Instagram)
4. Design chat system (WhatsApp)
5. Design notification system
6. Design search autocomplete
7. Design recommendation system
8. Design distributed cache
9. Design distributed rate limiter
10. Design video streaming (YouTube)

AI-Specific Problems:
11. Design an LLM API gateway + vector store (RAG)
12. Design a model serving/prediction service
13. Design a feature store

For AI Engineer roles, weave in:
- GPU/TPU serving, model caching
- Vector databases (Pinecone, FAISS) for RAG
- Batch vs online inference
```

---

## Key Components Cheat Sheet

```
Component          Purpose                  Tool
──────────────────────────────────────────────────
Load Balancer      Route traffic            Nginx, ALB
Reverse Proxy      Hide backend, SSL        Nginx
CDN                Static content           CloudFront
Cache              Fast reads               Redis
Message Queue      Async decoupling         Kafka, SQS
SQL DB             Transactions, joins      PostgreSQL
NoSQL              Flexible schema          MongoDB
Search Index       Full-text                Elasticsearch
Object Storage     Files/images             S3
Vector DB          Embeddings (RAG)         FAISS, Pinecone
Monitoring         Metrics/logs             Prometheus, Grafana
```

---

## Summary

```
Component         Purpose
──────────────────────────────
Load Balancer     Distribute traffic
Cache             Fast data access
Database          Store data
Message Queue     Async communication
CDN               Serve static content

Key ideas:
- Start simple (monolith), scale when needed
- Cache + LB + async for high traffic
- Trade-offs everywhere (CAP, consistency vs availability)
- Always clarify requirements before designing
```
