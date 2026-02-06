from fastapi import FastAPI
from router import post_router

app = FastAPI()

@app.get("/")
async def welcome() -> dict:
    return { "message": "Hello, World" }

app.include_router(post_router)
