from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Simple CRUD API")


class Item(BaseModel):
    title: str
    description: str = ""


class ItemUpdate(BaseModel):
    title: str | None = None
    description: str | None = None


# In-memory store
items: dict[int, dict] = {}
next_id = 1


@app.get("/items")
def list_items():
    """List all items."""
    return list(items.values())


@app.get("/items/{item_id}")
def get_item(item_id: int):
    """Get a single item by ID."""
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")
    return items[item_id]


@app.post("/items")
def create_item(item: Item):
    """Create a new item."""
    global next_id
    data = {"id": next_id, "title": item.title, "description": item.description}
    items[next_id] = data
    next_id += 1
    return data


@app.put("/items/{item_id}")
def update_item(item_id: int, item: ItemUpdate):
    """Update an existing item."""
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")
    if item.title is not None:
        items[item_id]["title"] = item.title
    if item.description is not None:
        items[item_id]["description"] = item.description
    return items[item_id]


@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    """Delete an item."""
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")
    del items[item_id]
    return {"ok": True}
