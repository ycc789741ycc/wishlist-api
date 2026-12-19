from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from app.storage import get_store


class WishCreate(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    description: str = ""
    priority: int = Field(default=3, ge=1, le=5)


class Wish(WishCreate):
    id: int
    votes: int = 0


store = get_store()


@asynccontextmanager
async def lifespan(app: FastAPI):
    store.setup()  # 服務啟動時執行一次：準備好資料庫
    yield


app = FastAPI(title="功能許願池", lifespan=lifespan)


@app.get("/")
def home():
    return {"message": "歡迎來到功能許願池！"}


@app.get("/health")
def health():
    return {"status": "ok", "storage": store.name}


@app.get("/wishes")
def list_wishes() -> list[Wish]:
    wishes = [Wish(**row) for row in store.list()]
    # 票數多的在前；票數一樣時，先許願的在前
    return sorted(wishes, key=lambda w: (-w.votes, w.id))


@app.post("/wishes", status_code=201)
def create_wish(data: WishCreate) -> Wish:
    return store.add(data.model_dump())


@app.post("/wishes/{wish_id}/vote")
def vote(wish_id: int) -> Wish:
    wish = store.vote(wish_id)
    if wish is None:
        raise HTTPException(status_code=404, detail="找不到這個許願")
    return wish
