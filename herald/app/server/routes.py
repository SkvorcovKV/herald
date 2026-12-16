from __future__ import annotations

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pathlib import Path

app = FastAPI(title="Герольд", version="1.0.0")

STATIC_DIR = Path(__file__).resolve().parent.parent / "static"

app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")


@app.get("/")
async def index() -> FileResponse:
    """Отдаёт главную страницу SPA-редактора."""
    return FileResponse(str(STATIC_DIR / "index.html"))


@app.get("/api/ping")
async def ping() -> dict[str, str]:
    """Идентификация экземпляра приложения (ФТ-04)."""
    return {"app": "gerald"}


@app.get("/api/health")
async def health() -> dict[str, str]:
    """Проверка работоспособности сервера."""
    return {"status": "ok", "app": "gerald"}