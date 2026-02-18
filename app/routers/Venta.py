from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.db import get_db
from app.schemas.Venta_schema import VentaCreate, VentaOut, VentaUpdate
from app.crud.Venta import create_venta, get_ventas, get_venta_by_id, update_venta, delete_venta

router = APIRouter(prefix="/ventas", tags=["Ventas"])

@router.post("/", response_model=VentaOut, status_code=status.HTTP_201_CREATED) 
def create_venta_endpoint(payload: VentaCreate, db: Session = Depends(get_db)):
    return create_venta(db, payload)

@router.delete("/{venta_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_venta_endpoint(venta_id: int, db: Session = Depends(get_db)):
    venta = get_venta_by_id(db, venta_id)
    if not venta:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Venta no encontrada")
    delete_venta(db, venta)
    return None

@router.put("/{venta_id}", response_model=VentaOut)
def update_venta_endpoint(venta_id: int, payload: VentaUpdate, db: Session = Depends(get_db)):
    venta = get_venta_by_id(db, venta_id)
    if not venta:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Venta no encontrada")
    return update_venta(db, venta, payload)

@router.get("/", response_model=list[VentaOut])
def get_ventas_endpoint(db: Session = Depends(get_db)):
    return get_ventas(db)   

@router.get("/{venta_id}", response_model=VentaOut)
def get_venta_by_id_endpoint(venta_id: int, db: Session = Depends(get_db)):
    venta = get_venta_by_id(db, venta_id)
    if not venta:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Venta no encontrada")
    return venta

