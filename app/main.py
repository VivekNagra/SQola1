from __future__ import annotations

from fastapi import FastAPI

from app.routers.tasks import router as tasks_router

app = FastAPI(title="SQola1 - Task Manager API", version="1.0.0")
app.include_router(tasks_router)

@app.get("/health")
def health() -> dict:
    return {"status": "ok"}
