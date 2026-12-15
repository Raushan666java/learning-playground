"""
FastAPI CRUD API — Practice Template
Run: uvicorn placement/05-fastapi/practice/crud-api:app --reload
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

app = FastAPI(title="Placement Practice API")

# === Data Model ===
class Item(BaseModel):
    name: str
    description: Optional[str] = None
    price: float

class ItemResponse(Item):
    id: int

# === In-Memory Database ===
items_db = {}
counter = 0

# === CRUD Endpoints ===

@app.post("/items/", response_model=ItemResponse)
def create_item(item: Item):
    """Create a new item"""
    global counter
    counter += 1
    items_db[counter] = {"id": counter, **item.model_dump()}
    return items_db[counter]

@app.get("/items/")
def list_items():
    """List all items"""
    return list(items_db.values())

@app.get("/items/{item_id}", response_model=ItemResponse)
def get_item(item_id: int):
    """Get item by ID"""
    if item_id not in items_db:
        raise HTTPException(404, "Item not found")
    return items_db[item_id]

@app.put("/items/{item_id}", response_model=ItemResponse)
def update_item(item_id: int, item: Item):
    """Update item"""
    if item_id not in items_db:
        raise HTTPException(404, "Item not found")
    items_db[item_id] = {"id": item_id, **item.model_dump()}
    return items_db[item_id]

@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    """Delete item"""
    if item_id not in items_db:
        raise HTTPException(404, "Item not found")
    del items_db[item_id]
    return {"message": "Deleted"}

# === Challenge: Add these features ===
# 1. Add query parameters to list_items (skip, limit, search)
# 2. Add authentication dependency
# 3. Add SQLAlchemy database
# 4. Add async routes
# 5. Add tests with TestClient
