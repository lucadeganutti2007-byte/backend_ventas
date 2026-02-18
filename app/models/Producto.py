from sqlalchemy import Column, Integer, String, Numeric
from app.core.db import Base

class Producto(Base):
    __tablename__ = "productos"

    id = Column(Integer, primary_key=True, index=True)
    marca = Column(String, index=True, nullable=False)
    modelo = Column(String, index=True, nullable=False)
    precio = Column(Numeric(precision=10, scale=2), nullable=False)
    descripcion = Column(String, nullable=True)
    stock = Column(Integer, default=0, nullable=False)