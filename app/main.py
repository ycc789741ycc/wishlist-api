from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="功能許願池")


class WishCreate(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    description: str = ""


class Wish(WishCreate):
    id: int
    votes: int = 0


wishes: list[Wish] = []


@app.get("/")
def home():
    return {"message": "歡迎來到功能許願池！"}


@app.get("/wishes")
def list_wishes() -> list[Wish]:
    # 票數多的在前；票數一樣時，先許願的在前
    return sorted(wishes, key=lambda w: (-w.votes, w.id))


@app.post("/wishes", status_code=201)
def create_wish(data: WishCreate) -> Wish:
    wish = Wish(id=len(wishes) + 1, **data.model_dump())
    wishes.append(wish)
    return wish


@app.post("/wishes/{wish_id}/vote")
def vote(wish_id: int) -> Wish:
    for wish in wishes:
        if wish.id == wish_id:
            wish.votes += 1
            return wish
    raise HTTPException(status_code=404, detail="找不到這個許願")
