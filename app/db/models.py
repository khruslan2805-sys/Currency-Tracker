# Модели базы данных
from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db.base import Base

class Request(Base):
    __tablename__ = "requests"
    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime(timezone=True), server_default=func.now())
    endpoint = Column(String, nullable=False)

    responses = relationship("Response", back_populates="request")  # связь с ответами

class Response(Base):
    __tablename__ = "responses"
    id = Column(Integer, primary_key=True, index=True)
    request_id = Column(Integer, ForeignKey("requests.id"))
    currency = Column(String, nullable=False)
    rate = Column(Float, nullable=False)

    request = relationship("Request", back_populates="responses")  # связь с запросом

