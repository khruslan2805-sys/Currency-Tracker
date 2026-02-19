# endpoint /health
from fastapi import APIRouter
from app.core.metrics import metrics

router = APIRouter()

@router.get("/health")
async def health():
    # возвращаем статистику запросов
    return metrics

