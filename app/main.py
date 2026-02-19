# Главный файл FastAPI
from fastapi import FastAPI
from app.api.health import router as health_router
from app.services.scheduler import start_scheduler

app = FastAPI(title="Currency Tracker API")

app.include_router(health_router)  # подключаем health endpoint

# старт фонового scheduler при запуске FastAPI
@app.on_event("startup")
async def startup_event():
    start_scheduler()

