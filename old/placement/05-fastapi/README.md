# 05 — FastAPI & Backend (10 chapters)

## Topics
REST API → FastAPI Basics → Pydantic → DI → Auth → SQLAlchemy → Async → Testing → Error Handling → Deployment

## Core Pattern

```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Item(BaseModel):
    name: str
    price: float

@app.post("/items/")
def create_item(item: Item):
    return {"message": f"Created {item.name}"}
```

## Practice Files

| File | Build |
|------|-------|
| `practice/crud-api.py` | Full CRUD with SQLite |
| `practice/auth-jwt.py` | JWT authentication |
| `practice/di-patterns.py` | Dependency injection |
| `practice/async-routes.py` | Async endpoints |

## Run

```powershell
cd placement/05-fastapi/practice
pip install fastapi uvicorn sqlalchemy
uvicorn crud-api:app --reload
# Visit http://localhost:8000/docs
```
