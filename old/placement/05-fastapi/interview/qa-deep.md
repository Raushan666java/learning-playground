# FastAPI Interview Q&A — Deep Dive

> 15 questions with 300-word answers, tradeoffs, examples, and "why" explanations.
> Target: Backend/AI-ML engineer interviews at 10-12 LPA.

---

## Q1: What is FastAPI and why is it faster than Flask/Django?

FastAPI is a modern Python web framework built on **Starlette** (ASGI) and **Pydantic** (validation). It's faster than Flask and Django for three reasons:

**1. ASGI vs WSGI:** Flask/Django use WSGI (synchronous, one-thread-per-request). FastAPI uses ASGI (async, event-loop). Under high I/O concurrency (database calls, external APIs), ASGI handles 10-100x more concurrent connections because threads aren't blocked waiting for I/O.

**2. Pydantic validation:** Request/response validation happens at the framework level using Pydantic models. Flask requires manual validation or libraries like Marshmallow. FastAPI generates JSON Schema from Python type hints and validates automatically — fewer bugs, less boilerplate.

**3. Auto-generated OpenAPI:** Every endpoint gets automatic Swagger (OpenAPI) docs at `/docs`. No extra code. This is huge for API-first development and frontend team collaboration.

**When to NOT use FastAPI:**
- If your team knows Django well and needs the admin panel, ORM, and ecosystem
- If you need synchronous-only simplicity (Flask is simpler for basic APIs)
- If you need mature ecosystem plugins (Django has 20+ years of packages)

**Real example:** A chatbot API serving 10K concurrent WebSocket connections. Flask can't handle this (WSGI blocks). FastAPI with async handles it natively because WebSocket connections don't block the event loop.

---

## Q2: Explain async/await in FastAPI. When does it actually help?

`async/await` in Python means "non-blocking I/O." When you `await` something, the event loop switches to another task instead of blocking the thread.

**When async helps:**
- External API calls (`httpx.AsyncClient.get(...)`)
- Database queries (async drivers: `asyncpg`, `motor`)
- File I/O (reading/writing files)
- WebSocket connections

**When async does NOT help:**
- CPU-bound work (image processing, ML inference, JSON parsing)
- Synchronous libraries (they block the event loop)
- Simple CRUD with small traffic (sync FastAPI is fine)

**The critical mistake:** Using `async def` with a synchronous library like `requests` or `psycopg2` inside. This blocks the entire event loop. You must use async equivalents: `httpx` instead of `requests`, `asyncpg` instead of `psycopg2`.

```python
# BAD: blocks event loop
@app.get("/slow")
async def slow():
    result = requests.get("https://api.example.com")  # BLOCKS!
    return result.json()

# GOOD: non-blocking
@app.get("/fast")
async def fast():
    async with httpx.AsyncClient() as client:
        result = await client.get("https://api.example.com")  # YIELDS
    return result.json()
```

**When to use sync:** Use `def` (not `async def`) for CPU-bound endpoints. FastAPI automatically runs them in a threadpool, preventing event loop blocking.

---

## Q3: How does dependency injection work in FastAPI? Give a real example.

Dependency injection (DI) means FastAPI "injects" dependencies (database connections, auth, config) into your endpoint function instead of you creating them manually.

**Three types:**
1. **Simple:** `def get_db(): yield SessionLocal()` — yields a DB session
2. **Class-based:** `class Auth: def __call__(self, token: str): ...`
3. **Nested:** Dependencies can depend on other dependencies

```python
from fastapi import Depends, HTTPException

# Database dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Auth dependency
def get_current_user(token: str = Header(...), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.token == token).first()
    if not user:
        raise HTTPException(status_code=401, detail="Invalid token")
    return user

# Endpoint uses both
@app.get("/orders")
def list_orders(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return db.query(Order).filter(Order.user_id == user.id).all()
```

**Why DI matters:**
- **Testability:** Mock dependencies in tests (`def get_test_db(): yield mock_db`)
- **Reusability:** Same auth logic across 50 endpoints
- **Clean code:** Endpoint focuses on business logic, not infrastructure
- **Automatic validation:** Query params, headers, body are all validated from the signature

**Real interview follow-up:** "How do you handle dependency scoping?" Answer: Use `yield` dependencies for request-scoped resources (DB connections), return dependencies for singleton-like resources (config, cache clients).

---

## Q4: How do you handle authentication in FastAPI? Compare JWT vs session tokens.

**JWT (JSON Web Tokens):**
- Stateless: server doesn't store session. Token contains all claims.
- Client sends token in `Authorization: Bearer <token>` header.
- Server verifies signature (HMAC or RSA) without database lookup.
- Problem: can't revoke tokens until expiry. Need a blacklist (Redis) for logout.

**Session tokens:**
- Stateful: server stores session data in Redis/DB.
- Client sends session ID in cookie.
- Server looks up session in Redis on every request.
- Easy to revoke (delete session from Redis).

**When to use which:**
- **JWT:** Microservices (no shared session store), mobile apps, stateless APIs
- **Session:** Server-rendered apps, when you need instant revocation

**Refresh tokens:** Use short-lived access tokens (15min) + long-lived refresh tokens (7 days). Refresh tokens rotate on use. Store refresh tokens in DB for revocation.

```python
# JWT flow
@app.post("/login")
def login(email: str, password: str, db: Session = Depends(get_db)):
    user = authenticate_user(email, password)
    access_token = create_access_token(data={"sub": user.id}, expires_delta=timedelta(minutes=15))
    refresh_token = create_refresh_token(data={"sub": user.id})
    return {"access_token": access_token, "refresh_token": refresh_token}
```

**Security best practices:**
- Store JWT in `httpOnly` cookie (not localStorage — XSS safe)
- Use RS256 (asymmetric) for microservices, HS256 for single-server
- Set short expiry (15min access, 7d refresh)
- Validate `iss`, `aud`, `exp` claims

---

## Q5: How do you test FastAPI applications? What testing strategy do you use?

**Three levels of testing:**

**1. Unit tests (fast, isolated):** Test business logic without HTTP. Use `TestClient` for simple endpoints, mock external services.

```python
from fastapi.testclient import TestClient

def test_create_order():
    response = client.post("/orders", json={"product_id": 1, "quantity": 2})
    assert response.status_code == 201
    assert response.json()["total_amount"] > 0
```

**2. Integration tests (real DB):** Use test database, test full request cycle including DB operations.

```python
@pytest.fixture
def test_db():
    db = TestingSessionLocal()
    yield db
    db.close()

def test_order_with_real_db(test_db):
    # Create user, place order, verify in DB
    user = create_test_user(test_db)
    response = client.post("/orders", json={"product_id": 1})
    assert response.status_code == 201
    order = test_db.query(Order).first()
    assert order.user_id == user.id
```

**3. Contract tests (API contracts):** Verify OpenAPI schema matches implementation. Use `schemathesis` for property-based testing.

**Testing strategy:**
- 80% unit tests (business logic, validators)
- 15% integration tests (DB, external APIs)
- 5% contract tests (API schema)

**Mock external services:** Use `respx` for HTTP mocking, `pytest-mock` for dependency injection.

**CI integration:** Run tests on every PR. Use `pytest-xdist` for parallel execution. Target: all tests pass in <2 minutes.

---

## Q6: How do you handle file uploads in FastAPI?

```python
from fastapi import UploadFile, File

@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    content = await file.read()
    # Save to disk or S3
    with open(f"uploads/{file.filename}", "wb") as f:
        f.write(content)
    return {"filename": file.filename, "size": len(content)}
```

**Key considerations:**

**1. Large files:** Don't read entire file into memory. Stream to disk/S3:
```python
async def upload_large(file: UploadFile):
    CHUNK_SIZE = 1024 * 1024  # 1MB
    with open(f"uploads/{file.filename}", "wb") as buffer:
        while chunk := await file.read(CHUNK_SIZE):
            buffer.write(chunk)
```

**2. File validation:** Check MIME type, file size, extension:
```python
ALLOWED_TYPES = {"image/jpeg", "image/png", "application/pdf"}
MAX_SIZE = 10 * 1024 * 1024  # 10MB

@app.post("/upload-validated")
async def upload_validated(file: UploadFile = File(...)):
    if file.content_type not in ALLOWED_TYPES:
        raise HTTPException(400, "Invalid file type")
    content = await file.read()
    if len(content) > MAX_SIZE:
        raise HTTPException(400, "File too large")
```

**3. S3 integration:** For production, upload directly to S3 using presigned URLs:
```python
import boto3

@app.post("/presigned-url")
def get_presigned_url(filename: str):
    s3 = boto3.client('s3')
    url = s3.generate_presigned_url(
        'put_object',
        Params={'Bucket': 'my-bucket', 'Key': f'uploads/{filename}'},
        ExpiresIn=3600
    )
    return {"upload_url": url}
```

**4. Security:** Never trust client-provided filenames. Sanitize and generate unique names.

---

## Q7: How do you design a REST API in FastAPI? What makes a good API?

**REST principles:**
- Resources are nouns (`/users`, `/orders`), not verbs (`/getUsers`)
- HTTP methods: GET (read), POST (create), PUT (replace), PATCH (update), DELETE
- Status codes: 200 (OK), 201 (Created), 400 (Bad Request), 404 (Not Found), 422 (Validation Error)

**Good API design:**

```python
# Resource-based URLs
GET    /users              # list users
POST   /users              # create user
GET    /users/{id}         # get user
PUT    /users/{id}         # replace user
PATCH  /users/{id}         # partial update
DELETE /users/{id}         # delete user

# Nested resources
GET    /users/{id}/orders  # user's orders
POST   /users/{id}/orders  # create order for user

# Filtering, sorting, pagination
GET    /users?city=Mumbai&is_premium=true&sort=-signup_date&page=1&limit=20
```

**Versioning:** Use URL prefix: `/api/v1/users`, `/api/v2/users`. Never break v1.

**Error format:**
```python
@app.exception_handler(HTTPException)
async def custom_error(request, exc):
    return JSONResponse(
        status_code=exc.status_code,
        content={"error": exc.detail, "path": str(request.url), "timestamp": datetime.now().isoformat()}
    )
```

**Pagination:**
```python
@app.get("/users")
def list_users(page: int = 1, limit: int = 20, db: Session = Depends(get_db)):
    users = db.query(User).offset((page-1)*limit).limit(limit).all()
    total = db.query(User).count()
    return {"data": users, "total": total, "page": page, "pages": ceil(total/limit)}
```

**Idempotency:** POST creates new resources (non-idempotent). PUT replaces (idempotent). Use idempotency keys for POST to prevent duplicate creation.

---

## Q8: How do you handle CORS in FastAPI?

CORS (Cross-Origin Resource Sharing) controls which domains can access your API. Without CORS, browsers block cross-origin requests.

```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://myfrontend.com"],  # NOT "*" in production
    allow_credentials=True,  # cookies, auth headers
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["*"],
)
```

**How it works:**
- Browser sends `OPTIONS` preflight request first
- Server responds with allowed origins/methods/headers
- Browser only sends actual request if preflight passes

**Common mistakes:**
1. `allow_origins=["*"]` — doesn't work with `allow_credentials=True`
2. Forgetting `allow_headers` — custom headers like `Authorization` get blocked
3. Not handling `OPTIONS` — some frameworks don't automatically respond to preflight

**Production setup:**
- List specific origins, never `*`
- Use environment variables for origins (different per env)
- Set `max_age` to cache preflight results (avoids OPTIONS on every request)

---

## Q9: How do you use middleware in FastAPI? Give practical examples.

Middleware intercepts every request/response. It's useful for logging, auth, rate limiting, and error handling.

```python
import time
from fastapi import Request

@app.middleware("http")
async def timing_middleware(request: Request, call_next):
    start = time.time()
    response = await call_next(request)
    duration = time.time() - start
    response.headers["X-Process-Time"] = str(round(duration, 4))
    return response
```

**Practical middleware examples:**

**1. Request logging:**
```python
@app.middleware("http")
async def log_requests(request: Request, call_next):
    print(f"{request.method} {request.url.path} - {request.client.host}")
    response = await call_next(request)
    print(f"  -> {response.status_code}")
    return response
```

**2. Authentication check:**
```python
@app.middleware("http")
async def auth_middleware(request: Request, call_next):
    if request.url.path in ["/docs", "/openapi.json", "/login"]:
        return await call_next(request)  # skip auth for public routes
    token = request.headers.get("Authorization")
    if not token:
        return JSONResponse(status_code=401, content={"error": "Missing token"})
    # Validate token...
    return await call_next(request)
```

**3. Rate limiting:**
```python
from collections import defaultdict
import time

rate_limits = defaultdict(list)

@app.middleware("http")
async def rate_limit_middleware(request: Request, call_next):
    client_ip = request.client.host
    now = time.time()
    rate_limits[client_ip] = [t for t in rate_limits[client_ip] if now - t < 60]
    if len(rate_limits[client_ip]) >= 100:  # 100 req/min
        return JSONResponse(status_code=429, content={"error": "Rate limit exceeded"})
    rate_limits[client_ip].append(now)
    return await call_next(request)
```

**Middleware execution order:** Last added = first executed. Add logging last (so it wraps everything).

---

## Q10: How do you handle background tasks in FastAPI?

**Use cases:** Sending emails, processing uploaded files, generating reports, ML inference.

**Three approaches:**

**1. FastAPI BackgroundTasks (simple, in-process):**
```python
from fastapi import BackgroundTasks

def send_email(email: str, message: str):
    # simulate email sending
    time.sleep(2)
    print(f"Email sent to {email}")

@app.post("/subscribe")
def subscribe(email: str, background_tasks: BackgroundTasks):
    background_tasks.add_task(send_email, email, "Welcome!")
    return {"status": "subscribed"}
```
Limitation: runs in same process. If process dies, task is lost.

**2. Celery (production, distributed):**
```python
from celery import Celery

celery_app = Celery("tasks", broker="redis://localhost:6379")

@celery_app.task
def process_order(order_id: int):
    # heavy processing
    return {"status": "completed"}

@app.post("/orders")
def create_order(order: OrderCreate):
    order = db.create(order)
    process_order.delay(order.id)  # async via Celery
    return order
```

**3. Redis Queue (lightweight):**
```python
import redis
import json

r = redis.Redis()

def enqueue_task(queue_name: str, payload: dict):
    r.lpush(queue_name, json.dumps(payload))

# Worker
def worker():
    while True:
        _, task = r.brpop("default_queue")
        data = json.loads(task)
        process(data)
```

**When to use which:**
- **BackgroundTasks:** Simple, one-off tasks, dev/small projects
- **Celery:** Production, multiple workers, monitoring (Flower), retry logic
- **Redis Queue:** Lightweight alternative to Celery, simpler setup

---

## Q11: How do you handle database operations in FastAPI? Compare SQLAlchemy vs raw SQL.

**SQLAlchemy ORM (recommended for most cases):**
```python
from sqlalchemy.orm import Session

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    orders = relationship("Order", back_populates="user")

@app.get("/users/{user_id}")
def get_user(user_id: int, db: Session = Depends(get_db)):
    return db.query(User).filter(User.id == user_id).first()
```

**Raw SQL (when performance matters):**
```python
@app.get("/analytics")
def get_analytics(db: Session = Depends(get_db)):
    result = db.execute("""
        SELECT category, SUM(amount) as total
        FROM orders JOIN products ON orders.product_id = products.id
        GROUP BY category ORDER BY total DESC
    """)
    return result.fetchall()
```

**When to use raw SQL:**
- Complex analytics queries (CTEs, window functions)
- Performance-critical paths (avoid ORM overhead)
- Database-specific features (PostgreSQL JSONB, full-text search)

**When to use ORM:**
- CRUD operations (faster to write, less bugs)
- Relationships (lazy loading, eager loading)
- Migrations (Alembic works with ORM models)

**Best practice:** Use ORM for 80% of queries. Use raw SQL for complex analytics. Always parameterize raw SQL to prevent injection.

---

## Q12: How do you deploy a FastAPI application?

**Deployment stack:**
```
Client -> Nginx (reverse proxy) -> Uvicorn (ASGI server) -> FastAPI app -> Database
```

**Dockerfile:**
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "4"]
```

**Docker Compose:**
```yaml
services:
  api:
    build: .
    ports: ["8000:8000"]
    environment:
      - DATABASE_URL=postgresql://user:pass@db:5432/mydb
      - REDIS_URL=redis://redis:6379
    depends_on: [db, redis]
  db:
    image: postgres:15
    volumes: [pgdata:/var/lib/postgresql/data]
  redis:
    image: redis:7
```

**Production checklist:**
- [ ] Use `--workers 4` (or 2x CPU cores)
- [ ] Set `--limit-concurrency 1000` to prevent OOM
- [ ] Enable `--access-log` for debugging
- [ ] Use Nginx as reverse proxy (SSL termination, static files)
- [ ] Health check endpoint: `GET /health`
- [ ] Graceful shutdown: handle SIGTERM, drain connections
- [ ] Environment variables for secrets (never hardcode)
- [ ] Structured logging (JSON format for log aggregation)

**Cloud options:**
- AWS: ECS Fargate (serverless containers) or EC2
- GCP: Cloud Run (auto-scaling)
- Azure: Container Apps
- Serverless: AWS Lambda with Mangum adapter

---

## Q13: How do you handle error handling and validation in FastAPI?

**Pydantic validation (automatic):**
```python
from pydantic import BaseModel, EmailStr, Field

class UserCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    email: EmailStr
    age: int = Field(..., ge=0, le=150)

@app.post("/users")
def create_user(user: UserCreate):
    return user  # auto-validated
```

**Custom validation:**
```python
from pydantic import validator

class OrderCreate(BaseModel):
    product_id: int
    quantity: int

    @validator('quantity')
    def quantity_must_be_positive(cls, v):
        if v <= 0:
            raise ValueError('Quantity must be positive')
        return v
```

**HTTPException for business logic:**
```python
@app.get("/users/{user_id}")
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user
```

**Global exception handler:**
```python
@app.exception_handler(ValueError)
async def value_error_handler(request, exc):
    return JSONResponse(status_code=400, content={"error": str(exc)})

@app.exception_handler(Exception)
async def generic_error_handler(request, exc):
    return JSONResponse(status_code=500, content={"error": "Internal server error"})
```

**Custom response model (hide internal fields):**
```python
class UserResponse(BaseModel):
    id: int
    name: str
    email: str
    class Config:
        from_attributes = True

@app.get("/users/{user_id}", response_model=UserResponse)
def get_user(user_id: int):
    ...
```

---

## Q14: How do you use WebSockets in FastAPI?

```python
from fastapi import WebSocket, WebSocketDisconnect

class ConnectionManager:
    def __init__(self):
        self.active: list[WebSocket] = []

    async def connect(self, ws: WebSocket):
        await ws.accept()
        self.active.append(ws)

    def disconnect(self, ws: WebSocket):
        self.active.remove(ws)

    async def broadcast(self, message: str):
        for conn in self.active:
            await conn.send_text(message)

manager = ConnectionManager()

@app.websocket("/ws/{client_id}")
async def websocket_endpoint(ws: WebSocket, client_id: str):
    await manager.connect(ws)
    try:
        while True:
            data = await ws.receive_text()
            await manager.broadcast(f"{client_id}: {data}")
    except WebSocketDisconnect:
        manager.disconnect(ws)
```

**Use cases:** Chat apps, live dashboards, collaborative editing, real-time notifications.

**Key considerations:**
- **Reconnection:** Client should auto-reconnect with exponential backoff
- **Heartbeat:** Send ping every 30s to detect dead connections
- **Scaling:** Use Redis Pub/Sub to broadcast across multiple server instances
- **Authentication:** Validate token in the initial WebSocket handshake

---

## Q15: How do you optimize FastAPI performance?

**1. Async everything:**
```python
# Use async drivers
import asyncpg  # async PostgreSQL
import httpx    # async HTTP
import redis.asyncio as aioredis  # async Redis
```

**2. Connection pooling:**
```python
from sqlalchemy.ext.asyncio import create_async_engine

engine = create_async_engine(
    "postgresql+asyncpg://user:pass@localhost/db",
    pool_size=20,
    max_overflow=10,
    pool_pre_ping=True,
)
```

**3. Caching:**
```python
from fastapi_cache import FastAPICache
from fastapi_cache.backends.redis import RedisBackend

FastAPICache.init(RedisBackend(redis), prefix="api-cache")

@app.get("/products")
@cache(expire=300)  # cache for 5 minutes
def list_products():
    return db.query(Product).all()
```

**4. Response compression:**
```python
from fastapi.middleware.gzip import GZipMiddleware
app.add_middleware(GZipMiddleware, minimum_size=1000)
```

**5. Batch operations:**
```python
# BAD: N+1 query
@app.get("/users-with-orders")
def get_users():
    users = db.query(User).all()
    for user in users:
        user.orders = db.query(Order).filter(Order.user_id == user.id).all()  # N queries!
    return users

# GOOD: single query with joins
@app.get("/users-with-orders")
def get_users():
    return db.query(User).options(joinedload(User.orders)).all()  # 1 query
```

**6. Pagination:** Never return all records. Always paginate.

**7. Nginx caching:** Cache static responses at the Nginx level.
