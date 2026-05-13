from fastapi import FastAPI

from app.routes.issuses import router as issues_router
from app.middleware.timer import timer_middleware
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.include_router(issues_router)
app.middleware("http")(timer_middleware)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

item = [{"id": 1, "name": "Item 1"}, {"id": 2, "name": "Item 2"}]


@app.get("/health")
def health():
    return {"message": "Server is running"}


@app.get("/items")
def get_items():
    return item


@app.get("/items/{item_id}")
def read_items(item_id: int):
    for i in item:
        if i["id"] == item_id:
            return i
    return {"message": "Item not found"}


@app.post("/items")
def create_item(name: str):
    new_item = {"id": len(item) + 1, "name": name}
    item.append(new_item)
    return new_item
