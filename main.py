from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from typing import Annotated

app = FastAPI(
    # docs_url=None
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://yourname.github.io"],
    allow_methods=["POST", "GET"],
    allow_headers=["Authorization", "Content-Type"],
)

models = [
    "qwen3.5:4b",
    "gemma4:e2b"
]

@app.get("/api/models/")
async def modelsAPI():
    return {
        "models": models
    }

@app.frontend("/", directory="dist", fallback="main.html")
async def g():
