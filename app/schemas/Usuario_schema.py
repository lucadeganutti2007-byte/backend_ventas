from pydantic import BaseModel, ConfigDict, Field


#---Entrada---
class UsuarioCreate(BaseModel):
    nombre: str
    email: str
    password: str = Field(min_length=8)
    rol: str = "Cliente"

class UsuarioUpdate(BaseModel): 
    nombre: str | None = None
    email: str | None = None
    password: str | None = Field(default=None, min_length=8)
    rol: str | None = None

#---Salida---
class UsuarioOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    nombre: str
    email: str
    rol: str

    
