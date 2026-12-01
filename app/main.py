from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

app = FastAPI(title="Adyen Hitter")

STATIC_DIR = Path(__file__).parent / "static"

items: dict[int, dict] = {}
next_id = 1


class ItemIn(BaseModel):
    name: str = Field(min_length=1, max_length=200)


class Item(ItemIn):
    id: int


@app.get("/api/health")
def health() -> dict:
    return {"status": "ok"}


@app.get("/api/items")
def list_items() -> list[Item]:
    return [Item(**item) for item in items.values()]


@app.post("/api/items", status_code=201)
def create_item(payload: ItemIn) -> Item:
    global next_id
    item = Item(id=next_id, name=payload.name)
    items[next_id] = item.model_dump()
    next_id += 1
    return item


@app.delete("/api/items/{item_id}", status_code=204)
def delete_item(item_id: int) -> None:
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")
    del items[item_id]


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")
