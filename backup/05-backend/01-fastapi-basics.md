# FastAPI Basics

---

## Learning Objectives
- Understand what FastAPI is
- Master API creation and endpoints
- Learn Pydantic models
- Practice with real examples

---

## 1. What is FastAPI?

FastAPI is a modern, fast web framework for building APIs with Python.

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Hello World"}
```

---

## 2. Installation

```bash
pip install fastapi uvicorn
```

---

## 3. Basic API

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Hello World"}

@app.get("/users/{user_id}")
def get_user(user_id: int):
    return {"user_id": user_id}

# Run with: uvicorn main:app --reload
```

---

## 4. Pydantic Models

```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class User(BaseModel):
    name: str
    age: int
    email: str

@app.post("/users")
def create_user(user: User):
    return {"message": f"User {user.name} created"}

@app.get("/users/{user_id}")
def get_user(user_id: int):
    return {"user_id": user_id}
```

---

## 5. Request Methods

```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Item(BaseModel):
    name: str
    price: float
    is_available: bool = True

# GET - Read
@app.get("/items/{item_id}")
def read_item(item_id: int):
    return {"item_id": item_id}

# POST - Create
@app.post("/items")
def create_item(item: Item):
    return {"message": f"Item {item.name} created"}

# PUT - Update
@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item):
    return {"message": f"Item {item_id} updated"}

# DELETE - Delete
@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    return {"message": f"Item {item_id} deleted"}
```

---

## 6. Query Parameters

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/search")
def search(q: str, limit: int = 10, skip: int = 0):
    return {
        "query": q,
        "limit": limit,
        "skip": skip
    }
```

---

## 7. Database Integration

```python
from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()

# In-memory database
users_db = []

class User(BaseModel):
    name: str
    age: int

@app.post("/users", response_model=User)
def create_user(user: User):
    users_db.append(user)
    return user

@app.get("/users", response_model=List[User])
def get_users():
    return users_db

@app.get("/users/{user_id}", response_model=User)
def get_user(user_id: int):
    if user_id < len(users_db):
        return users_db[user_id]
    return {"error": "User not found"}
```

---

## 8. Real-World Example

```python
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

app = FastAPI()

class Task(BaseModel):
    title: str
    description: Optional[str] = None
    completed: bool = False

class TaskResponse(Task):
    id: int
    created_at: datetime

tasks_db = []
task_id_counter = 0

@app.post("/tasks", response_model=TaskResponse)
def create_task(task: Task):
    global task_id_counter
    task_id_counter += 1
    task_response = TaskResponse(
        id=task_id_counter,
        created_at=datetime.now(),
        **task.dict()
    )
    tasks_db.append(task_response)
    return task_response

@app.get("/tasks", response_model=List[TaskResponse])
def get_tasks(completed: Optional[bool] = None):
    if completed is not None:
        return [t for t in tasks_db if t.completed == completed]
    return tasks_db

@app.get("/tasks/{task_id}", response_model=TaskResponse)
def get_task(task_id: int):
    for task in tasks_db:
        if task.id == task_id:
            return task
    raise HTTPException(status_code=404, detail="Task not found")

@app.put("/tasks/{task_id}", response_model=TaskResponse)
def update_task(task_id: int, task: Task):
    for i, t in enumerate(tasks_db):
        if t.id == task_id:
            updated = TaskResponse(
                id=task_id,
                created_at=t.created_at,
                **task.dict()
            )
            tasks_db[i] = updated
            return updated
    raise HTTPException(status_code=404, detail="Task not found")

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    for i, task in enumerate(tasks_db):
        if task.id == task_id:
            tasks_db.pop(i)
            return {"message": f"Task {task_id} deleted"}
    raise HTTPException(status_code=404, detail="Task not found")
```

---

## 9. Exercises

### Exercise 1: User API
```python
# Create a User API with CRUD operations
# - Create user
# - Get all users
# - Get user by ID
# - Update user
# - Delete user

# Write your code here
```

### Exercise 2: Product API
```python
# Create a Product API with:
# - Product name, price, quantity
# - Search by name
# - Filter by price range
# - Get total inventory value

# Write your code here
```

### Exercise 3: Todo API
```python
# Create a Todo API with:
# - Create todo
# - Mark as complete
# - Filter by status
# - Delete todo

# Write your code here
```

---

## 10. Interview Questions

### Q1: What is FastAPI?
**Answer:**
Modern Python web framework for building APIs with automatic documentation.

### Q2: What is Pydantic?
**Answer:**
Data validation library using Python type annotations.

### Q3: What is the difference between GET and POST?
**Answer:**
- `GET`: Read data, parameters in URL
- `POST`: Create data, parameters in body

### Q4: What is HTTPException?
**Answer:**
Exception for returning HTTP error responses.

```python
from fastapi import HTTPException
raise HTTPException(status_code=404, detail="Not found")
```

### Q5: What is async in FastAPI?
**Answer:**
Asynchronous functions for non-blocking operations.

```python
@app.get("/async")
async def async_endpoint():
    return {"message": "Async endpoint"}
```

### Q6: What is the difference between path parameter and query parameter?
**Answer:** Path params are part of the URL (`/users/5`, required, identifies a resource). Query params are `?key=value` after the URL (`/users?limit=10`, optional, filters/sorts).

### Q7: How does FastAPI auto-generate documentation?
**Answer:** FastAPI inspects Pydantic models + route signatures to generate interactive Swagger UI at `/docs` and ReDoc at `/redoc`. No extra config.

### Q8: What is dependency injection in FastAPI?
**Answer:** Declare dependencies as function parameters; FastAPI resolves/handles them. Used for auth, DB sessions, shared logic.

```python
from fastapi import Depends

def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()

@app.get("/users")
def get_users(db=Depends(get_db)):
    return db.query(User).all()
```

### Q9: How would you serve a machine-learning model via FastAPI?
**Answer:** Load the model once at startup (module-level or `@app.on_event("startup")` / `lifespan`), expose a `/predict` POST endpoint that accepts input via Pydantic, runs inference, returns probabilities. Keep pre-processing and post-processing separate.

```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()
model = None  # load once

class Item(BaseModel):
    features: list[float]

@app.post("/predict")
def predict(item: Item):
    pred = model.predict([item.features])
    return {"prediction": pred.tolist()}
```

### Q10: What is Pydantic v2 and how does `model_dump()` differ from `dict()`?
**Answer:** `dict()` is v1; v2 uses `model_dump()`. Prefer `model_dump()` for current versions.

---

## AI/ML Inference Endpoint Pattern

Building a production model API:

```python
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import asyncio

app = FastAPI(title="AI Model API")

@asynccontextmanager  # load model once, reuse across requests
async def lifespan(app):
    global model, vec
    model = load_model()      # load once at startup
    vec = load_vectorizer()
    yield
    model = None

app = FastAPI(lifespan=lifespan)

class PredictRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=1000)

class PredictResponse(BaseModel):
    label: str
    confidence: float

@app.post("/predict", response_model=PredictResponse)
def predict(req: PredictRequest):
    try:
        features = vec.transform([req.text])
        proba = model.predict_proba(features)[0]
        label = int(proba.argmax())
        return PredictResponse(label=str(label), confidence=float(proba[label]))
    except Exception:
        raise HTTPException(status_code=500, detail="Inference failed")

# /docs gives interactive Swagger UI + request/response schema
```

**Why this matters for AI Engineers:** FastAPI is the de-facto framework for serving ML/LLM models (behind an inference server). Know it well.

---

## Common Mistakes to Avoid

```python
# ❌ Mistake 1: Loading model per request (slow!)
@app.post("/predict")
def predict(item: Item):
    model = torch.load("model.pt")  # ❌ loads every call!
    return model(item.features)

# ✅ Load once at startup (lifespan/module level)

# ❌ Mistake 2: Blocking async with CPU-bound inference
# Don't run CPU-heavy inference in async def without a worker
# Use a thread pool or run in sync def

# ❌ Mistake 3: Not validating input
# Use Pydantic Field constraints (min/max length, ranges)

# ❌ Mistake 4: Swallowing exceptions (500 without detail)
# Raise HTTPException with meaningful status codes

# ❌ Mistake 5: Returning raw numpy arrays
# FastAPI can't serialize numpy by default — convert to lists

# ❌ Mistake 6: Global mutable state without care
# Be careful with shared lists across requests in concurrency
```

---

## 15+ Practice Problems

```
1. CRUD API for books (id, title, author, year)
2. Todo API with status filter + sorting
3. User API with unique email validation
4. Product catalog with price-range search
5. API that returns Fibonacci / prime numbers
6. Weather endpoint that converts temperature units
7. Text analyzer: word count, char count, vowels
8. Sentiment endpoint using a saved model
9. Simple /predict ML endpoint
10. API with pagination (skip/limit) + total count
11. Auth middleware (token check via dependency)
12. File upload endpoint (UploadFile)
13. Background task: send email / process after response
14. Rate-limited endpoint (custom middleware)
15. Group stats endpoint (avg, min, max from list)
```

---

## Quick Reference Card

```python
# Sync route (blocking)
@app.get("/x")
def get(): ...

# Async route (non-blocking I/O)
@app.get("/x")
async def get(): ...

# Path param with type
@app.get("/users/{id}")
def get_user(id: int): ...

# Query params with defaults
@app.get("/items")
def list_items(limit: int = 10, skip: int = 0): ...

# Request body (Pydantic)
@app.post("/items")
def create(item: Item): ...

# Status codes
@app.post("/items", status_code=201)
def create(item: Item): ...

# Response model (filters output)
@app.post("/items", response_model=ItemOut)

# Errors
raise HTTPException(status_code=404, detail="Not found")

# Dependencies
def f(db=Depends(get_db)): ...

# Run
# uvicorn main:app --reload --port 8000
```

---

## Summary

| Feature | Description |
|---------|-------------|
| @app.get() | GET endpoint |
| @app.post() | POST endpoint |
| @app.put() | PUT endpoint |
| @app.delete() | DELETE endpoint |
| BaseModel | Pydantic model |
| HTTPException | HTTP error |
| Query params | URL parameters |
| Path params | URL path parameters |

**AI Engineer note:** FastAPI + Pydantic is the core of model-serving APIs. Master the inference endpoint pattern — load model once, validate with Pydantic, return JSON.

---

## Next: Machine Learning
We'll cover Linear Regression, Logistic Regression, and more.
