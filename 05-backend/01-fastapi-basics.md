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

---

## 11. Summary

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

---

## Next: Machine Learning
We'll cover Linear Regression, Logistic Regression, and more.
