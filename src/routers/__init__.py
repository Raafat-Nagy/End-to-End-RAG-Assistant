from fastapi import APIRouter

from . import chat, health, ingestion, upload

api_router = APIRouter(prefix="")

# api_router.include_router(health.router)
api_router.include_router(upload.router)
api_router.include_router(ingestion.router)
api_router.include_router(chat.router)
