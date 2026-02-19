# Настройка логирования
import logging

logging.basicConfig(
    filename="app.log",  # логируем в файл
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

