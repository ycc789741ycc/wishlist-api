from fastapi import FastAPI

app = FastAPI(title="功能許願池")


@app.get("/")
def home():
    return {"message": "歡迎來到功能許願池！"}
