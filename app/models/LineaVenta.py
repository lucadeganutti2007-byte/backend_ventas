from sqlalchemy import Column, Integer, Numeric, ForeignKey
from sqlalchemy.orm import relationship
from app.core.db import Base


class LineaVenta(Base):
    __tablename__ = "lineas_venta"

    id = Column(Integer, primary_key=True)
    venta_id = Column(Integer, ForeignKey("ventas.id"),nullable=False,index=True)
    producto_id = Column(Integer, ForeignKey("productos.id"),nullable=False,index=True)
    cantidad = Column(Integer, nullable=False)
    precio_unitario = Column(Numeric(precision=10, scale=2), nullable=False)

    venta = relationship("Venta", back_populates="lineas")
