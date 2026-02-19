# Получаем курсы валют через API
import requests
from app.core.config import API_URL, API_KEY
from app.core.logging import logger

def fetch_currency_rates():
    try:
        response = requests.get(API_URL, timeout=5)
        response.raise_for_status()
        data = response.json()
        return data.get("rates", {})
    except Exception as e:
        logger.error(f"Ошибка запроса API: {e}")
        return {}

