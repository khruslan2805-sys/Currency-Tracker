# Конфигурация проекта
import os
from dotenv import load_dotenv

load_dotenv()  # загружаем .env

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/currency_db")
API_KEY = os.getenv("EXCHANGE_API_KEY", "demo")
API_URL = os.getenv("EXCHANGE_API_URL", "https://open.er-api.com/v6/latest/USD")
FETCH_INTERVAL_MINUTES = int(os.getenv("FETCH_INTERVAL_MINUTES", 1))

