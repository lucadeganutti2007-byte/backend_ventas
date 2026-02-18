from decimal import Decimal
from pydantic import BaseModel, ConfigDict, Field


#---Entrada---
class ProductoCreate(BaseModel):
    marca: str
    modelo: str
    precio: Decimal = Field(gt=0)
    descripcion: str = None
    stock: int = Field(default=0, ge=0)

class ProductoUpdate(BaseModel):
    marca: str | None = None
    modelo: str | None = None
    precio: Decimal | None = Field(default=None, gt=0)
    descripcion: str | None = None
    stock: int | None = Field(default=None, ge=0)

#---Salida---
class ProductoOut(BaseModel):   
    model_config = ConfigDict(from_attributes=True)

    id: int
    marca: str
    modelo: str
    precio: Decimal
    descripcion: str = None
    stock: int

    
