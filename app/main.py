from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="功能許願池")


class WishCreate(BaseModel):
    title: str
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
    return wishes


@app.post("/wishes", status_code=201)
def create_wish(data: WishCreate) -> Wish:
    wish = Wish(id=len(wishes) + 1, **data.model_dump())
    wishes.append(wish)
    return wish
