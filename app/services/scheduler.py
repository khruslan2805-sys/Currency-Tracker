# Фоновый scheduler для периодических запросов
import threading
import time
from app.services.currency_client import fetch_currency_rates
from app.services.repository import save_rates
from app.core.config import FETCH_INTERVAL_MINUTES

def scheduler_loop():
    while True:
        rates = fetch_currency_rates()
        if rates:
            save_rates(rates)
        time.sleep(FETCH_INTERVAL_MINUTES * 60)

def start_scheduler():
    thread = threading.Thread(target=scheduler_loop, daemon=True)
    thread.start()

