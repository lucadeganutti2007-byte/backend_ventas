from decimal import Decimal
from pydantic import BaseModel
from pydantic import ConfigDict, Field


#---Entrada---
class LineaVentaCreate(BaseModel):
    venta_id: int
    producto_id: int
    cantidad: int = Field(gt=0)
    precio_unitario: Decimal = Field(gt=0)

class LineaVentaUpdate(BaseModel):
    cantidad: int | None = Field(default=None, gt=0)
    precio_unitario: Decimal | None = Field(default=None, gt=0)



            
#---Salida---
class LineaVentaOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    venta_id: int
    producto_id: int
    cantidad: int
    precio_unitario: Decimal
