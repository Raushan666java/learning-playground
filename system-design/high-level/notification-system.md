# Notification System — High-Level Design

## Requirements

### Functional
- Users receive notifications via email, SMS, push, in-app
- Support templates (welcome, alert, promo, OTP)
- Priority queuing (critical > transactional > promotional)
- Scheduled and immediate delivery
- Unsubscribe / opt-out per channel
- Delivery status tracking (sent, delivered, failed, bounced)
- Retry with exponential backoff (max 3 attempts)

### Non-Functional
- **Availability**: 99.9% (8.7h downtime/year)
- **Latency**: < 500ms for critical, < 5min for bulk
- **Throughput**: 10M notifications/day, 500/s peak
- **Durability**: No notification loss (write-ahead log)
- **Scalability**: Add workers horizontally per channel

## Architecture

```mermaid
graph TB
    subgraph Clients
        A[Web/Mobile App]
        B[Admin Dashboard]
    end

    subgraph API Layer
        C[API Gateway]
        D[Notification Service]
    end

    subgraph Queues
        E[Critical Queue]
        F[Transactional Queue]
        G[Promotional Queue]
    end

    subgraph Workers
        H[Email Worker]
        I[SMS Worker]
        J[Push Worker]
        K[In-App Worker]
    end

    subgraph Storage
        L[(PostgreSQL - Templates/Users)]
        M[(Redis - Rate Limiter)]
        N[(S3 - Logs)]
    end

    subgraph External
        O[SendGrid / SES]
        P[Twilio / AWS SNS]
        Q[FCM / APNs]
        R[WebSocket / SSE]
    end

    A --> C
    B --> C
    C --> D
    D --> E & F & G
    E --> H & I & J & K
    F --> H & I & J & K
    G --> H & I & J & K
    H --> O
    I --> P
    J --> Q
    K --> R
    D <--> L
    D <--> M
    H & I & J & K --> N
```

## Components

### Notification Service
- REST API: `POST /notifications/send`, `GET /notifications/{id}/status`
- Validates payload, resolves user preferences, selects channels
- Enforces rate limits per user per channel (e.g. max 5 SMS/hour)

### Queue Layer (RabbitMQ / Kafka)
- Topic-based: `critical`, `transactional`, `promotional`
- Consumers pull from their assigned queues
- Dead-letter queue for failed deliveries after retries

### Workers
- **Email Worker**: Renders HTML via Handlebars, sends via SES/SendGrid
- **SMS Worker**: Truncates to 160 chars, sends via Twilio
- **Push Worker**: Sends FCM (Android) / APNs (iOS) payloads
- **In-App Worker**: Pushes via WebSocket to connected clients

### Template Engine
- Stored in PostgreSQL with variables: `{{name}}`, `{{link}}`
- Versioned for audit trail

## Database Schema

```sql
CREATE TABLE users (
  id UUID PRIMARY KEY,
  email TEXT, phone TEXT,
  push_token TEXT,
  preferences JSONB -- {"email":true, "sms":false}
);

CREATE TABLE notifications (
  id UUID PRIMARY KEY,
  user_id UUID REFERENCES users(id),
  channel TEXT, -- email|sms|push|in_app
  template_id UUID,
  status TEXT,  -- queued|sent|delivered|failed|bounced
  payload JSONB,
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP
);

CREATE TABLE templates (
  id UUID PRIMARY KEY,
  name TEXT UNIQUE,
  subject TEXT,
  body TEXT,
  variables TEXT[],
  version INT DEFAULT 1
);

CREATE INDEX idx_notifications_user_status ON notifications(user_id, status);
CREATE INDEX idx_notifications_created ON notifications(created_at);
```

## API Design

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/v1/notifications/send` | Send notification |
| GET | `/api/v1/notifications/{id}` | Get delivery status |
| GET | `/api/v1/notifications?user_id=X` | List user notifications |
| POST | `/api/v1/templates` | Create template |
| PUT | `/api/v1/users/{id}/preferences` | Update channel prefs |
| POST | `/api/v1/users/{id}/unsubscribe` | Unsubscribe channel |

```json
POST /api/v1/notifications/send
{
  "user_id": "uuid",
  "channel": "email",
  "template": "welcome",
  "variables": { "name": "Alice", "link": "https://..." },
  "priority": "transactional",
  "schedule_at": null
}
```

## Trade-offs & Scaling

| Challenge | Solution |
|-----------|----------|
| **Thundering herd** | Rate limiter (Redis + token bucket). Queue instead of direct call |
| **Notification loss** | Write to DB before enqueuing; idempotency key on retry |
| **Template rendering perf** | Cache compiled templates in Redis, invalidate on version change |
| **Bulk sends** | Batch worker pulls 100 messages at once, sends via bulk API |
| **Multi-region** | Deploy workers per region; route via latency-based DNS |
| **Cost control** | SMS cost > email > push. Cap daily SMS per user |
| **Deliverability** | Webhook callbacks from SES/Twilio update status. Dashboard for bounces |
