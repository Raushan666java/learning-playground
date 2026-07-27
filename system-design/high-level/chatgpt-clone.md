# ChatGPT Clone — High-Level Design

## Requirements

### Functional
- Multi-turn chat with context window (up to 128K tokens)
- Real-time streaming of responses (SSE / WebSocket)
- User authentication and conversation history
- Rate limiting per user tier (free: 20 req/day, pro: unlimited)
- Content moderation (toxicity, PII, prompt injection)
- Multi-model support (GPT-4, Claude, custom fine-tuned)
- System prompt / instructions per conversation

### Non-Functional
- **TTFT** (Time To First Token): < 500ms
- **TPS** (Tokens Per Second): > 50 for streaming
- **Availability**: 99.95% (with LLM provider fallback)
- **Concurrency**: 10K simultaneous users
- **Cost efficiency**: Cache frequent prompts, batch non-urgent

## Architecture

```mermaid
graph TB
    subgraph Clients
        A[Web App]
        B[Mobile App]
        C[API Client]
    end

    subgraph Edge
        D[Cloudflare / CDN]
        E[API Gateway]
        F[Rate Limiter]
        G[Load Balancer]
    end

    subgraph Services
        H[Auth Service]
        I[Chat Service]
        J[Context Manager]
        K[Moderation Service]
    end

    subgraph Storage
        L[(PostgreSQL - Users)]
        M[(MongoDB - Conversations)]
        N[(Redis - Session/Cache)]
        O[(S3 - File Attachments)]
    end

    subgraph LLM Layer
        P[LLM Router]
        Q[OpenAI API]
        R[Anthropic API]
        S[Custom Model]
    end

    subgraph Observability
        T[Prometheus + Grafana]
        U[ELK Stack]
    end

    A --> D --> E
    B --> E
    C --> E
    E --> F --> G
    G --> H & I
    I --> J --> K
    J --> P
    P --> Q & R & S
    I <--> L
    I <--> M
    I <--> N
    I <--> O
    I --> T --> U
```

## Components

### API Gateway
- Routes requests, terminates TLS, enforces JWT auth
- `POST /v1/chat/completions` — streaming response via SSE
- `GET /v1/conversations` — list user's chats
- WebSocket endpoint for real-time interaction

### Chat Service
- Orchestrates the full flow: validate → moderate → build context → call LLM → stream
- Maintains conversation state in memory during active sessions
- Persists messages to MongoDB on completion

### Context Manager
- Truncates oldest messages when exceeding context window (128K tokens)
- Applies tokens-per-message limit: system (2K), user (4K), assistant (4K)
- Implements sliding window: keep last N turns + summary of earlier turns
- Uses `tiktoken` tokenizer for accurate count

### Moderation Service
- Pre-LLM: check prompt injection, toxic content, PII (regex + ml model)
- Post-LLM: check output for harmful content
- Scores: 0.0–1.0; threshold > 0.8 blocks and logs

### LLM Router
- Routes to LLM provider based on model field in request
- Fallback chain: primary → secondary → queue for retry
- Provider health checks every 10s via heartbeat endpoint
- Cost tracking per model per user

## Streaming Implementation

```
Client                           Server
  |                                |
  |-- POST /v1/chat/completions -->|
  |    {model, messages, stream}   |
  |                                |
  |<-- HTTP 200 (text/event-stream)|
  |    event: delta                |
  |    data: {"token":"Hello"}     |
  |    event: delta                |
  |    data: {"token":" world"}    |
  |    event: done                 |
  |    data: {"usage": {...}}      |
```

Server calls LLM provider API in streaming mode, forwards each chunk as SSE.
If connection drops, client reconnects with `last_event_id` for resume.

## Scaling Strategy

| Concern | Approach |
|---------|----------|
| **TTFT** | Keep warm connections to LLM providers. Pool connections with `keep-alive` |
| **Throughput** | Horizontal scaling of chat service behind ALB. Auto-scale on CPU > 70% |
| **Context storage** | MongoDB sharded by `user_id`. TTL index on conversations > 30 days |
| **Rate limiting** | Redis sorted sets per user per tier. Sliding window of 1 hour |
| **LLM failover** | Circuit breaker: after 3 failures in 1 min, fallback to secondary provider |
| **Cost** | Cache repeated queries (e.g. "what is 2+2") in Redis with 1 hour TTL. Batch non-streaming for analytics |
| **Cold start** | Pre-warm Node.js containers. Use provisioned concurrency on Lambda |
| **Monitoring** | Prometheus metrics: TTFT p50/p95/p99, TPS, error rate, token usage dashboard |

## Trade-offs

- **Stateless vs Stateful**: Stateless chat service (store context in DB) simplifies scaling but adds latency. Option: sticky sessions + Redis for hot conversations
- **Streaming vs Polling**: SSE streaming for response, WebSocket for bidirectional (edit, cancel). Polling is simpler but wastes bandwidth
- **One LLM vs Multi**: Multi-model adds complexity but avoids vendor lock-in and allows cost optimization
- **Synchronous vs Async**: Streaming requires synchronous connection to LLM. Batch processing (e.g. summarization) can be async
