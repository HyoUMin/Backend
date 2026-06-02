from fastapi import FastAPI
from typing import Optional

app = FastAPI(
    title = "FastAPI 예제",
    description =  "간단한 FastAPI 서버 예제입니다.",
    version = "1.0.0"
)

@app.get("/")
async def read_root():
    return {"message": "안녕하세요! FastAPI 서버입니다."}