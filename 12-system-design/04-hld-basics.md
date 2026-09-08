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
**Answer:** Consistency, Availability, Partition tolerance — can only have 2 of 3.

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
```
