from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Enum
from sqlalchemy.orm import relationship
from datetime import datetime
from src.db import Base
import enum

class PartialState(enum.Enum):
    NUEVA = "NUEVA"
    ASIGNADA = "ASIGNADA"
    EN_PROGRESO = "EN_PROGRESO"
    PENDIENTE = "PENDIENTE"
    COMPLETADA = "COMPLETADA"
    CERRADA_SIN_SOLUCIÓN = "CERRADA_SIN_SOLUCIÓN"
    VENCIDA = "VENCIDA"

class Order(Base):
    __tablename__ = "orders"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    description = Column(String, nullable=True)
    creator = Column(String(128), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    areas = relationship("OrderArea", back_populates="order")
    history = relationship("OrderHistory", back_populates="order")

class Area(Base):
    __tablename__ = "areas"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(128), unique=True, nullable=False)
    description = Column(String, nullable=True)

class OrderArea(Base):
    __tablename__ = "order_areas"
    id = Column(Integer, primary_key=True, index=True)
    order_id = Column(Integer, ForeignKey("orders.id"))
    area_id = Column(Integer, ForeignKey("areas.id"))
    assigned_to = Column(String(128), nullable=True)
    state = Column(Enum(PartialState), default=PartialState.NUEVA)
    seconds_elapsed = Column(Integer, default=0)

    order = relationship("Order", back_populates="areas")

class OrderHistory(Base):
    __tablename__ = "order_history"
    id = Column(Integer, primary_key=True, index=True)
    order_id = Column(Integer, ForeignKey("orders.id"))
    timestamp = Column(DateTime, default=datetime.utcnow)
    actor = Column(String(128))
    from_state = Column(String(64))
    to_state = Column(String(64))
    note = Column(String, nullable=True)

    order = relationship("Order", back_populates="history")
