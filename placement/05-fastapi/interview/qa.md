# FastAPI & Backend — Interview Q&A

## Q1: How does FastAPI achieve high performance?
**A**: FastAPI builds on Starlette (ASGI framework) for async request handling and Pydantic v2 for data validation via Rust-backed pydantic-core (10-50x faster than pure Python validation). It runs on Uvicorn with uvloop (libuv-based event loop, 2-4x faster than asyncio). Async endpoints do not block the event loop during I/O, allowing a single worker to handle thousands of concurrent requests. For CPU-bound work, run in a thread pool executor to avoid blocking.

## Q2: Explain dependency injection in FastAPI.
**A**: FastAPI's Depends() declares dependencies as function parameters -- FastAPI resolves and injects them automatically. Dependencies can be functions (simple), classes (using yield for cleanup), or callables. Support sub-dependencies (dependency A depends on B), caching via UseCache=True (default), and overriding for testing with app.dependency_overrides. Example: a get_db dependency yields a session, closes it after the request. Auth dependencies check tokens and raise HTTPException on failure.

## Q3: What is Pydantic and how does FastAPI use it?
**A**: Pydantic is a data validation library using Python type hints to define schemas. Pydantic v2 uses Rust for core validation, achieving dramatic speedups. FastAPI uses it for: request body/query/path parameter validation, response serialization, automatic OpenAPI schema generation, and error messages with field-level detail. Define models with BaseModel, use Field() for constraints (min_length, ge, pattern), and nest models for complex structures.

## Q4: How do you handle authentication in FastAPI?
**A**: Use OAuth2PasswordBearer to extract the token from the Authorization header, then create a dependency that decodes and verifies the JWT using python-jose or PyJWT. Inject the current user into endpoints via Depends(get_current_user). For role-based access, create dependencies like require_admin that check user roles. FastAPI also supports API key authentication (Header or Query), HTTP Basic Auth, and OAuth2 with external providers.

## Q5: How do you test FastAPI endpoints?
**A**: Use TestClient from Starlette (synchronous) or httpx.AsyncClient (async) with pytest. Override dependencies for isolation: app.dependency_overrides[get_db] = override_get_db. Test status codes, response bodies, and error messages. For async tests, use pytest-asyncio. For database tests, use a test database and commit/rollback per test. Example: client.post("/users", json={"name": "test"}) asserts on response.status_code == 201.

## Q6: What's the difference between ASGI and WSGI?
**A**: WSGI (Web Server Gateway Interface) handles synchronous requests one at a time per worker (Flask, Django sync). ASGI (Asynchronous Server Gateway Interface) supports async and sync, handling WebSockets, HTTP/2, and long-lived connections. ASGI enables real-time apps (chat, live updates) and async database access. Uvicorn, Hypercorn, and Daphne are ASGI servers. Gunicorn with uvicorn workers is the standard production deployment.

## Q7: How do you structure a production FastAPI project?
**A**: Common structure: app/ with main.py (app creation, middleware), api/v1/ (routers organized by domain), schemas/ (Pydantic request/response models), services/ (business logic, no framework imports), models/ (SQLAlchemy or Tortoise ORM), core/ (config with pydantic-settings, security utilities, CORS), dependencies/ (reusable dependencies). Use APIRouter for modular routing, include_router in main.py. Separate concerns: routers handle HTTP, services handle logic, repositories handle data access.

## Q8: How does FastAPI handle CORS?
**A**: Add CORSMiddleware from Starlette with allow_origins (list of allowed origins), allow_methods, allow_headers, and allow_credentials. For development, you might use ["*"] but never in production. Configure in main.py: app.add_middleware(CORSMiddleware, allow_origins=["https://myapp.com"], allow_methods=["*"], allow_headers=["*"]). CORS preflight requests are OPTIONS; FastAPI handles them automatically when middleware is configured.

## Q9: How do you deploy a FastAPI app?
**A**: Run with gunicorn -k uvicorn.workers.UvicornWorker main:app --workers 4 behind Nginx or Caddy as a reverse proxy. Containerize with Docker, use multi-stage builds for small images, and add health checks. Deploy to AWS ECS/Fargate, Google Cloud Run, Kubernetes, or Railway. Set environment variables for config (never hardcode secrets). Use uvicorn directly in development. Set --timeout-keep-alive for long connections.

## Q10: What are background tasks in FastAPI?
**A**: BackgroundTasks (from starlette) runs functions after returning a response -- useful for sending emails, logging, or notifications. Inject it as a dependency: def endpoint(background: BackgroundTasks): background.add_task(send_email, ...). For heavier work, use Celery with Redis/RabbitMQ broker, ARQ for async task queues, or Procrastinate for PostgreSQL-based queues. BackgroundTasks runs in-process, so it blocks on restart and is not suitable for critical or long-running tasks.

## Q11: What are path parameters vs query parameters vs body parameters?
**A**: Path parameters are part of the URL: @app.get("/users/{user_id}") -- required, define resource identity. Query parameters come after ?: /users?page=1&limit=20 -- optional with defaults. Body parameters are JSON in the request body: def create(user: UserCreate) -- validated by Pydantic. Form data uses Form(...), file uploads use File(...). FastAPI auto-detects the parameter type from the function signature and generates accurate OpenAPI docs.

## Q12: How do you implement async vs sync endpoints in FastAPI?
**A**: Use async def for endpoints that await other async calls (async database drivers, httpx, aioredis). Use def (sync) for CPU-bound or synchronous library code -- FastAPI automatically runs sync endpoints in a threadpool. Mixing is fine: async endpoint calling a sync function blocks the event loop, so offload with await run_in_executor(None, sync_func, args). Never use time.sleep() in async; use await asyncio.sleep().

## Q13: What middleware does FastAPI support and how do you add custom middleware?
**A**: Middleware wraps every request/response. Built-in: CORSMiddleware, GZipMiddleware, TrustedHostMiddleware. Add custom middleware with @app.middleware("http") and a async def that calls await call_next(request). For ASGI-level middleware, subclass BaseHTTPMiddleware. Middleware executes in order: outermost first. Common uses: request logging, timing, error handling, rate limiting. Middleware runs for every request; for specific routes, use dependencies instead.

## Q14: How do you implement WebSockets in FastAPI?
**A**: Use @app.websocket("/ws") with an async def that accepts the connection via await websocket.accept(), receives via await websocket.receive_text(), and sends via await websocket.send_text(). Use WebSocketDisconnect exception for cleanup. For multiple clients, manage connections in a set and broadcast. FastAPI handles the protocol upgrade automatically. WebSockets bypass HTTP middleware; authenticate via query params or the initial handshake.

## Q15: Compare FastAPI vs Flask vs Django for API development.
**A**: FastAPI: async native, automatic OpenAPI docs, Pydantic validation, type-safe, fast performance. Best for modern APIs and microservices. Flask: lightweight, minimal opinions, huge ecosystem of extensions, sync-only (async via gevent). Best for simple APIs and prototypes. Django: full framework with ORM, admin, auth, templates built-in. Django REST Framework adds API features. Best for complex applications needing batteries-included. FastAPI is the clear winner for pure API development speed and type safety.

## Q16: How do you handle file uploads in FastAPI?
**A**: Use UploadFile and File as parameters: async def upload(file: UploadFile = File(...)). UploadFile has file object methods: await file.read(), file.filename, file.content_type. Save to disk: async with open(path, "wb") as f: f.write(await file.read()). For large files, use SpooledTemporaryFile to avoid loading into memory. Add file size validation. Store files on S3/GCS in production; never store user uploads on the application server filesystem.

## Q17: How do you implement rate limiting in FastAPI?
**A**: Use fastapi-limiter with Redis backend for production-grade rate limiting. Simpler: a custom middleware or dependency that tracks requests per IP using a dict or Redis with sliding window. Example: maintain a counter per IP in Redis with TTL, reject with 429 if exceeded. For per-user limiting, use the authenticated user's ID. For distributed systems, use Redis or a dedicated rate limiting service. Always return Retry-After header with 429 responses.

## Q18: How do you handle environment-based configuration in FastAPI?
**A**: Use pydantic-settings (BaseSettings) to load configuration from environment variables, .env files, or command line. Define a Settings class with typed fields and default values. Access via dependency injection or import. Example: class Settings(BaseSettings): database_url: str; debug: bool = False; model_config = SettingsConfigDict(env_file=".env"). This validates configuration at startup, fails fast on missing values, and supports type coercion.

## Q19: How do you version a FastAPI API?
**A**: Use path-based versioning with separate routers: app.include_router(v1_router, prefix="/api/v1"). Each version has its own router, schemas, and logic. For breaking changes, create v2/ with new schemas and deprecate v1 endpoints using deprecated=True in @app.get(). Alternative: header-based versioning via a custom dependency. Avoid query-parameter versioning (harder to cache). Always document deprecation timelines.

## Q20: How do you implement WebSockets with authentication?
**A**: WebSockets do not support standard HTTP middleware for auth. Options: pass token as query parameter (ws://host/ws?token=xxx) and validate in the endpoint, use the initial HTTP upgrade headers (WebSocket supports Authorization header in the handshake), or implement a two-phase connect: send token as first message after accept, disconnect if invalid. Validate JWT the same way as HTTP endpoints. Store authenticated user in connection state for subsequent messages.

## Q21: How do you implement pagination in a FastAPI endpoint?
Use query parameters `limit` and `offset` (or cursor-based). Validate bounds with query constraints; return a paginated response envelope. Keyset (cursor) pagination is preferred for large datasets and stable orderings — it avoids OFFSET's page-depth cost. Always pair pagination with ORDER BY on a unique column. FastAPI's `Query(ge=1, le=100)` validates the limit.

```python
from fastapi import FastAPI, Query

class Page(BaseModel):
    items: list[ItemOut]
    next_cursor: str | None
    total: int | None = None

@app.get("/items", response_model=Page)
def list_items(
    limit: int = Query(20, ge=1, le=100),
    cursor: str | None = Query(None),
    db: Session = Depends(get_db),
):
    q = db.query(Item).order_by(Item.id)
    if cursor:
        q = q.filter(Item.id > int(cursor))   # keyset: > last seen id
    items = q.limit(limit).all()
    next_cursor = str(items[-1].id) if len(items) == limit else None
    return Page(items=items, next_cursor=next_cursor)
```

## Q22: How do you use FastAPI's exception handlers and custom exception classes?
Define custom exceptions, then register handlers with `@app.exception_handler(MyError)`. FastAPI maps HTTPException to its status code automatically; unhandled built-in exceptions return 500. Custom handlers let you return a consistent error envelope (`{"error": {"code": ..., "message": ...}}`). Log the exception and include a request ID so production debugging traces back to the exact request.

```python
from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import JSONResponse

class OrderNotFound(Exception):
    def __init__(self, order_id: int):
        self.order_id = order_id

@app.exception_handler(OrderNotFound)
async def order_not_found_handler(request: Request, exc: OrderNotFound):
    # Log with request context
    return JSONResponse(
        status_code=404,
        content={"error": {"code": "ORDER_NOT_FOUND", "order_id": exc.order_id}},
    )

@app.get("/orders/{order_id}")
def get_order(order_id: int):
    order = ...  # lookup
    if order is None:
        raise OrderNotFound(order_id)
    return order
```

## Q23: What is the difference between OAuth2PasswordBearer, OAuth2PasswordRequestForm, and external OAuth2?
`OAuth2PasswordBearer(tokenUrl="auth/token")` only *extracts* the bearer token from the Authorization header — it does not validate. `OAuth2PasswordRequestForm` accepts form fields for username/password (used with the `/auth/token` endpoint). Together they implement the password flow of OAuth2 — a client gets a token, then uses it. External OAuth2 (Google/GitHub, or Keycloak/Auth0) delegates authentication: the app receives an authorization code, exchanges it for tokens, and validates the ID token's signature/audience. FastAPI is provider-agnostic — you wire any of these into a `get_current_user` dependency.

```python
from fastapi.security import OAuth2PasswordBearer
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/token")

def get_current_user(token: str = Depends(oauth2_scheme)) -> User:
    payload = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
    user = users.get(payload["sub"])
    if user is None:
        raise HTTPException(401, "Invalid token")
    return user

@app.post("/auth/token")
def login(form: OAuth2PasswordRequestForm = Depends()):
    user = authenticate(form.username, form.password)
    token = jwt.encode({"sub": user.id}, SECRET_KEY, algorithm="HS256")
    return {"access_token": token, "token_type": "bearer"}
```

## Q24: How do you handle database sessions correctly across requests?
Create a session per request via a generator dependency: yield the session, close it in `finally`. This guarantees cleanup even on exceptions. Use the same session for the whole request so transactions are consistent. Open transactions explicitly with `with db.begin():` for multi-statement atomic blocks. Avoid holding a session across awaited calls (session is not thread/event-loop safe in async SQLAlchemy — use `AsyncSession` instead).

```python
from sqlalchemy.orm import Session
from app.database import SessionLocal

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/users/{user_id}")
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = db.get(User, user_id)
    if not user:
        raise HTTPException(404, "User not found")
    return user
```

## Q25: What is the difference between startup, lifespan, and middleware initialization?
`@app.on_event("startup")` (deprecated) runs once before serving traffic. The modern approach is `lifespan`: an async context manager executed at app startup and shutdown, ideal for creating a DB pool, the Redis client, or a model in memory. Middleware wraps every request — not app startup. Key distinction: lifespan code runs once (state shared across requests); middleware runs per request. For expensive one-time resources (ML model load, DB engine), use lifespan.

```python
import time
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app):
    app.state.engine = create_async_engine(DATABASE_URL)   # startup
    app.state.model = load_inference_model()               # one model, shared
    yield
    await app.state.engine.dispose()                       # shutdown

app = FastAPI(lifespan=lifespan)

@app.middleware("http")
async def add_process_time(request, call_next):
    start = time.perf_counter()
    response = await call_next(request)
    response.headers["X-Process-Time"] = str(time.perf_counter() - start)
    return response
```

## Q26: How do you add security headers and rate limiting in production FastAPI?
Security headers: implement with middleware — HSTS, X-Content-Type-Options, X-Frame-Options, Content-Security-Policy. Use a library or a simple custom middleware. Rate limiting: `slowapi` (in-memory, single process) for development; `fastapi-limiter` + Redis for production (distributed, survives restarts, per-IP/per-user). Add `Cache-Control: no-store` for authenticated responses. TLS termination at the proxy (Nginx/Traefik/ALB), never in uvicorn.

```python
from fastapi.middleware.cors import CORSMiddleware

@app.middleware("http")
async def security_headers(request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = "no-referrer"
    response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
    return response

# Per-endpoint rate limit with slowapi (dev) — switch to Redis-backed in prod
from slowapi import Limiter
from slowapi.util import get_remote_address
limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter

@app.get("/search")
@limiter.limit("10/minute")
def search(request: Request):
    ...
```

---

## Common Mistakes

**1. Using async def when the endpoint does I/O-bound work synchronously**
```python
# WRONG: sync DB call in async endpoint blocks the event loop
@app.get("/users")
async def get_users():
    result = db.execute("SELECT * FROM users")  # blocking
    return result

# RIGHT: use sync def (FastAPI runs it in threadpool) or async driver
@app.get("/users")
async def get_users(db: Session = Depends(get_db)):
    result = await db.execute(select(User))  # async SQLAlchemy
    return result.scalars().all()
```

**2. Not using dependency overrides in tests**
```python
# WRONG: tests hit real database
def test_create_user():
    response = client.post("/users", json={"name": "test"})
    assert response.status_code == 201  # fails without DB

# RIGHT: override the dependency
from app.main import app
from app.database import get_db

def override_get_db():
    db = TestSessionLocal()
    try:
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db
def test_create_user():
    response = client.post("/users", json={"name": "test"})
    assert response.status_code == 201
```

**3. Returning internal errors without proper status codes**
```python
# WRONG: lets exceptions leak internal details
@app.get("/users/{id}")
def get_user(id: int):
    user = db.query(User).get(id)
    return user  # 200 even if None, or 500 if db error

# RIGHT: explicit error handling with proper status codes
from fastapi import HTTPException

@app.get("/users/{id}")
def get_user(id: int):
    user = db.query(User).get(id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user
```

**4. Defining Pydantic models without validation constraints**
```python
# WRONG: accepts empty strings, any length
class UserCreate(BaseModel):
    name: str
    email: str

# RIGHT: add validation constraints
from pydantic import Field, EmailStr

class UserCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    email: EmailStr
    age: int = Field(..., ge=0, le=150)
```

**5. Blocking the event loop with time.sleep**
```python
# WRONG: blocks ALL concurrent requests
import time
@app.get("/slow")
async def slow():
    time.sleep(5)  # blocking!
    return {"status": "done"}

# RIGHT: use async sleep
import asyncio
@app.get("/slow")
async def slow():
    await asyncio.sleep(5)
    return {"status": "done"}
```

**6. Not using lifespans for resource management**
```python
# WRONG: deprecated on_event, no cleanup guarantee
@app.on_event("startup")
def startup():
    app.state.db = create_connection()

# RIGHT: use lifespan context manager
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.db = create_connection()
    yield
    app.state.db.close()

app = FastAPI(lifespan=lifespan)
```

**7. Hardcoding configuration values**
```python
# WRONG: changes require code modification and redeployment
DATABASE_URL = "postgres://user:pass@localhost/db"
SECRET_KEY = "my-secret-key"

# RIGHT: use environment-based settings
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    database_url: str
    secret_key: str
    class Config:
        env_file = ".env"

settings = Settings()
```

**8. Forgetting CORS configuration in production**
```python
# WRONG: no CORS middleware — browser blocks all cross-origin requests
app = FastAPI()

# RIGHT: configure allowed origins explicitly
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://myapp.com"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

**9. Not validating response models**
```python
# WRONG: returning arbitrary data without schema enforcement
@app.get("/users")
def get_users():
    return db.query(User).all()  # could return internal fields

# RIGHT: use response_model to filter output
from pydantic import BaseModel

class UserOut(BaseModel):
    id: int
    name: str

@app.get("/users", response_model=list[UserOut])
def get_users():
    return db.query(User).all()  # only id and name returned
```

**10. Ignoring async context managers for database sessions**
```python
# WRONG: session leaks if an error occurs before explicit close
def get_db():
    db = SessionLocal()
    yield db
    db.close()  # never reached on exception

# RIGHT: use try/finally to guarantee cleanup
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
```

**11. Not using `response_model` for Pydantic serialization**
```python
# WRONG: leaking internal fields (password hashes, DB IDs) to clients
@app.get("/users/{id}")
def get_user(id: int, db: Session = Depends(get_db)):
    return db.query(User).get(id)   # returns every User column

# RIGHT: response_model filters to the public shape
class UserOut(BaseModel):
    id: int
    username: str
    email: EmailStr

@app.get("/users/{id}", response_model=UserOut)
def get_user(id: int, db: Session = Depends(get_db)):
    return db.query(User).get(id)
```

**12. Catching broad exceptions and returning 200**
```python
# WRONG: converts every failure into a success response with a flag
try:
    result = process(data)
    return {"ok": True, "result": result}
except Exception:
    return {"ok": False}   # 200 with error body! monitors won't catch it

# RIGHT: let FastAPI's handler return the proper status, log the real error
try:
    result = process(data)
except ValueError as e:
    raise HTTPException(422, str(e))
return {"ok": True, "result": result}
```

**13. Ignoring the thread pool size with sync endpoints**
```python
# Sync endpoints run in a fixed threadpool (default = up to 40 workers).
# A sync endpoint that calls a slow external API uses ONE thread per request.
# Combine: hold the CPU-heavy parts in sync def, then delegate I/O to async.
# For genuinely parallel external calls, switching to async + httpx wins you concurrency.
@app.get("/chain")
async def chain():
    r1 = await httpx.get("https://a.example.com/x")   # concurrent
    r2 = await httpx.get("https://b.example.com/y")   # concurrent
    ...
```

---

## Chapter Quiz (5 MCQ)

**Q1: What happens when you define a sync endpoint (def, not async def) in FastAPI?**
- A) It raises an error
- B) FastAPI automatically runs it in a threadpool
- C) It blocks the event loop
- D) It is treated as async

**Answer: B**

**Q2: What is the purpose of Depends() in FastAPI?**
- A) To define path parameters
- B) To declare and inject dependencies (DB sessions, auth, config)
- C) To add middleware to a route
- D) To create background tasks

**Answer: B**

**Q3: Which parameter should you use for a JSON request body?**
- A) Form(...)
- B) Query(...)
- C) A Pydantic BaseModel directly in the function signature
- D) Path(...)

**Answer: C**

**Q4: How do you override a dependency in tests?**
- A) app.dependency_overrides[original_dep] = test_dep
- B) app.override(original_dep, test_dep)
- C) TestClient(original_dep, test_dep)
- D) pytest.dependency(original_dep, test_dep)

**Answer: A**

**Q5: What is the advantage of using ASGI over WSGI?**
- A) ASGI is simpler to configure
- B) ASGI supports async, WebSockets, and long-lived connections
- C) ASGI uses less memory per worker
- D) ASGI does not require Python

**Answer: B**

---

## Summary

FastAPI interviews cluster around four themes: async/sync endpoint behavior and event loop safety, Pydantic validation and schema design, dependency injection (including testing with overrides), and production deployment (ASGI servers, middleware, CORS, configuration, security headers, rate limiting). The ability to explain *when* async helps and *when* it hurts — how to use lifespan for one-time resources, how to structure dependency-injected database sessions, and how to test endpoints in isolation — separates strong candidates from the rest.

## Key Takeaways

- `async def` endpoints must not call blocking code; `def` endpoints are automatically run in a threadpool.
- `Depends()` is FastAPI's dependency injection system — use it for DB sessions, auth, and config.
- Always use `response_model` to filter output and enforce schema; never return raw ORM objects.
- Pydantic v2 validates with Rust-backed pydantic-core — dramatically faster than v1.
- Override dependencies in tests with `app.dependency_overrides[dep] = override_dep`.
- Use `lifespan` context manager (not deprecated `on_event`) for DB pools, Redis, ML model loading.
- Database sessions must be created per request and closed in `finally` via a generator dependency.
- Security headers and rate limiting (Redis-backed) are production requirements, not optional extras.
- Use keyset/cursor pagination over offset for stable, deep-page-friendly results.
- CORS must be configured explicitly; never use `allow_origins=["*"]` in production.

---

## Next

- Continue with [06-docker-k8s/interview/qa.md](../06-docker-k8s/interview/qa.md) for Docker and Kubernetes interview prep
- See [05-fastapi/practice/](../05-fastapi/practice/) for hands-on FastAPI exercises
- Review the backend system design book for scaling and architecture patterns
