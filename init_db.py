# init_db.py
# Скрипт для создания всех таблиц в базе данных

from app.db.base import Base
from app.db.session import engine

def init_db():
    # Создаёт все таблицы, описанные в моделях SQLAlchemy
    print("Создаём таблицы в базе данных...")
    Base.metadata.create_all(bind=engine)
    print("Таблицы созданы успешно!")

if __name__ == "__main__":
    init_db()

