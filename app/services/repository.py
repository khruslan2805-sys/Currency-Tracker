# Работа с базой данных
from app.db.session import get_db
from app.db.models import Request, Response
from app.core.metrics import metrics

def save_rates(rates: dict):
    db = next(get_db())
    try:
        req = Request(endpoint="currency_rates")
        db.add(req)
        db.commit()
        db.refresh(req)
        for currency, rate in rates.items():
            db.add(Response(request_id=req.id, currency=currency, rate=rate))
        db.commit()
        metrics["total_requests"] += 1
    except Exception as e:
        metrics["failed_requests"] += 1
        db.rollback()
        raise e
    finally:
        db.close()

