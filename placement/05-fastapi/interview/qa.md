# FastAPI & Backend — Interview Q&A

## Q1: How does FastAPI achieve high performance?
**A**: FastAPI leverages Starlette (ASGI) for async request handling and Pydantic for fast data validation via Rust-backed `pydantic-core`. It runs on Uvicorn, a lightning-fast ASGI server, and supports async endpoints that don't block the event loop during I/O.

## Q2: Explain dependency injection in FastAPI.
**A**: FastAPI's `Depends()` lets you declare dependencies as function parameters—handling DB sessions, auth checks, or configs. Dependencies can be functions, classes, or callables, and FastAPI resolves them automatically, supporting sub-dependencies and caching via `functools.lru_cache`.

## Q3: What is Pydantic and how does FastAPI use it?
**A**: Pydantic is a data validation library that uses Python type hints to define schemas. FastAPI uses it for request/response models—validating, serializing, and generating OpenAPI docs automatically with zero extra code.

## Q4: How do you handle authentication in FastAPI?
**A**: Use OAuth2PasswordBearer for token extraction, then create a dependency that decodes and verifies JWT tokens. FastAPI's `Depends()` injects the current user into endpoints, and you can use scoped dependencies for role-based access control.

## Q5: How do you test FastAPI endpoints?
**A**: Use FastAPI's `TestClient` (from Starlette) with `pytest`. Create an app instance, override dependencies if needed, then make HTTP requests to endpoints and assert status codes, response bodies, and headers.

## Q6: What's the difference between an ASGI and WSGI server?
**A**: WSGI handles synchronous requests one at a time per worker (used by Flask/Django). ASGI supports both sync and async, handling WebSockets, HTTP/2, and long-lived connections—making it ideal for real-time apps and async backends.

## Q7: How do you structure a production FastAPI project?
**A**: Common structure: `app/` with `main.py`, `api/v1/` (routers), `schemas/` (Pydantic models), `services/` (business logic), `models/` (SQLAlchemy), `core/` (config, security), and `dependencies/`. Use `APIRouter` for modular routing and `lifespan` events for startup/shutdown.

## Q8: How does FastAPI handle CORS?
**A**: Add `CORSMiddleware` from Starlette, configuring `allow_origins`, `allow_methods`, and `allow_headers`. For development, you can allow all origins with `["*"]`; in production, restrict to your frontend's domain.

## Q9: How do you deploy a FastAPI app?
**A**: Use `uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4` behind a reverse proxy (Nginx or Caddy). Containerize with Docker, add health checks, and deploy to cloud runtimes like AWS ECS, Google Cloud Run, or Railway.

## Q10: What are background tasks in FastAPI?
**A**: `BackgroundTasks` lets you run operations after returning a response (e.g., sending emails, logging). For more complex jobs, use Celery or ARQ with a Redis/RabbitMQ broker—FastAPI's `BackgroundTasks` is only for lightweight post-response work.
