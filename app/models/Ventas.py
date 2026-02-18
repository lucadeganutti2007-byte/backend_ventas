from datetime import datetime

from sqlalchemy import Column, Integer, ForeignKey, DateTime, Numeric
from sqlalchemy.orm import relationship
from app.core.db import Base

class Venta(Base):
    __tablename__ = "ventas"

    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"), nullable=False)
    fecha_venta = Column(DateTime, default=datetime.now, nullable=False)
    total = Column(Numeric(precision=10, scale=2), nullable=False, default=0)

    lineas = relationship("LineaVenta", back_populates="venta", cascade="all, delete-orphan")
