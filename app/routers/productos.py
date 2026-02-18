from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.db import get_db
from app.schemas.Producto_schema import ProductoCreate, ProductoOut, ProductoUpdate
from app.crud.Productos import create_producto, delete_producto, get_producto_by_id, get_productos, update_producto

router = APIRouter(prefix="/productos", tags=["Productos"])


@router.post("", response_model=ProductoOut, status_code=status.HTTP_201_CREATED)
def crear(payload: ProductoCreate, db: Session = Depends(get_db)):
    return create_producto(db, payload)


@router.get("", response_model=list[ProductoOut])
def listar(db: Session = Depends(get_db)):
    return get_productos(db)

@router.get("/{producto_id}", response_model=ProductoOut)
def obtener(producto_id: int, db: Session = Depends(get_db)):
    producto = get_producto_by_id(db, producto_id)
    if not producto:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Producto no encontrado")
    return producto

@router.put("/{producto_id}", response_model=ProductoOut)
def actualizar(producto_id: int, payload: ProductoUpdate, db: Session = Depends(get_db)):
    producto = get_producto_by_id(db, producto_id)
    if not producto:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Producto no encontrado")
    return update_producto(db, producto, payload)

@router.delete("/{producto_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar(producto_id: int, db: Session = Depends(get_db)):  
    producto = get_producto_by_id(db, producto_id)
    if not producto:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Producto no encontrado")
    return delete_producto(db, producto)






