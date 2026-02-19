# Currency Tracker

Currency Tracker — сервис для отслеживания курсов валют, хранения истории запросов и ответов в базе данных PostgreSQL, с предоставлением REST API для мониторинга и интеграции.  

Проект написан на **FastAPI**, использует **SQLAlchemy**, **Alembic** для миграций и **Docker Compose** для быстрого развёртывания.

## Структура проекта

currency-tracker/
│
├── app/
│   ├── api/
│   │   └── health.py
│   ├── core/
│   │   ├── config.py
│   │   ├── logging.py
│   │   └── metrics.py
│   ├── db/
│   │   ├── base.py
│   │   ├── models.py
│   │   └── session.py
│   ├── services/
│   │   ├── currency_client.py
│   │   ├── repository.py
│   │   └── scheduler.py
│   └── main.py
├── alembic/
├── alembic.ini
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── .env.example

## Требования

- Docker ≥ 24  
- Docker Compose ≥ 2  
- Python 3.12 (для локального запуска без Docker)  

##  Настройка через Docker Compose

###  `.env`

```dotenv
POSTGRES_HOST=localhost
POSTGRES_PORT=5433
POSTGRES_DB=currency_db
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres
DATABASE_URL=postgresql+psycopg2://postgres:postgres@localhost:5433/currency_db
 Запуск сервисов
docker compose up -d
docker ps
 Создание базы данных
docker exec -it currency_db psql -U postgres
CREATE DATABASE currency_db;
\q
 Применение миграций
docker exec -it currency-tracker-web-1 alembic upgrade head
 Запуск приложения
docker exec -it currency-tracker-web-1 python -m uvicorn app.main:app --reload
Доступно по: http://127.0.0.1:8000

 Проверка API
Health-check:

curl http://127.0.0.1:8000/health
Пример ответа:

{"status": "ok"}
 Логи
docker logs -f currency-tracker-web-1
 Остановка и удаление контейнеров
docker compose down -v
 Локальный запуск без Docker
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt
python -m uvicorn app.main:app --reload

---

###  Создаём `.env.example`

```dotenv
POSTGRES_HOST=localhost
POSTGRES_PORT=5433
POSTGRES_DB=currency_db
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres
DATABASE_URL=postgresql+psycopg2://postgres:postgres@localhost:5433/currency_db
