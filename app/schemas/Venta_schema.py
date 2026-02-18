from decimal import Decimal
from pydantic import BaseModel, ConfigDict, Field
from typing import List
from datetime import datetime
from app.schemas.LineaVenta_schemas import LineaVentaOut


#---------------usuario----------------

#entrada
class ItemVenta(BaseModel):
    producto_id: int
    cantidad: int = Field(gt=0)

class VentaCreate(BaseModel):
    usuario_id: int
    items: List[ItemVenta] = Field(min_length=1)

#salida


class VentaOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    usuario_id: int
    fecha_venta: datetime
    total: Decimal
    lineas: List[LineaVentaOut]

class VentaUpdate(BaseModel):
    usuario_id: int | None = None
    fecha_venta: datetime | None = None
    total: Decimal | None = None


    #-------admin---------
#entrada
class VentaResumen(BaseModel):
    id: int
    usuario_id: int
    fecha_venta: datetime
    total: float

    class Config:
        from_attributes = True
    



