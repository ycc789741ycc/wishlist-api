from fastapi import FastAPI
from fastapi import FastAPI, HTTPException
from app.storage import get_store
from pydantic import BaseModel

app = FastAPI(title="功能許願池")
storage = get_store()


class WishCreate(BaseModel):
    title: str
    description: str = ""


class Wish(WishCreate):
    id: int
    votes: int = 0


# wishes: list[Wish] = []


@app.get("/")
def home():
    return {"message": "歡迎來到功能許願池！"}


@app.get("/wishes")
def list_wishes() -> list[Wish]:
    return [Wish(**wish) for wish in storage.list()]


@app.post("/wishes", status_code=201)
def create_wish(data: WishCreate) -> Wish:
    wish = Wish(**storage.add(data.model_dump()))
    return wish


@app.post("/wishes/{wish_id}/vote")
def vote(wish_id: int) -> Wish:
    # 交給 storage 真的把票數加上去；找不到時回傳 None
    wish = storage.vote(wish_id)
    if wish is None:
        raise HTTPException(status_code=404, detail="找不到這個許願")
    return Wish(**wish)


@app.delete("/wishes/{wish_id}")
def delete_wish(wish_id: int) -> Wish:
    # storage.delete() 只回傳成功與否，所以要先讀出來才能回傳被刪掉的那筆
    row = next((row for row in storage.list() if row["id"] == wish_id), None)
    if row is None or not storage.delete(wish_id):
        raise HTTPException(status_code=404, detail="找不到這個許願")
    return Wish(**row)
