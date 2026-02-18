from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.db import get_db  
from app.schemas.LineaVenta_schemas import LineaVentaOut, LineaVentaUpdate, LineaVentaCreate
from app.crud.LineaVenta import create_linea_venta, get_lineas_venta, get_linea_venta_by_id, update_linea_venta, delete_linea_venta 


router = APIRouter(prefix="/lineas_venta", tags=["Lineas de Venta"])

@router.post("/", response_model=LineaVentaOut, status_code=status.HTTP_201_CREATED)
def create_linea_venta_endpoint(payload: LineaVentaCreate, db: Session = Depends(get_db)):
    linea = create_linea_venta(db, payload)
    db.commit()
    db.refresh(linea)
    return linea

@router.get("/", response_model=list[LineaVentaOut])
def get_lineas_venta_endpoint(db: Session = Depends(get_db)):
    return get_lineas_venta(db)

@router.get("/{linea_venta_id}", response_model=LineaVentaOut)
def get_linea_venta_by_id_endpoint(linea_venta_id: int, db: Session = Depends(get_db)):
    linea_venta = get_linea_venta_by_id(db, linea_venta_id)
    if not linea_venta:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Linea de venta no encontrada")
    return linea_venta

@router.put("/{linea_venta_id}", response_model=LineaVentaOut)
def update_linea_venta_endpoint(linea_venta_id: int, payload: LineaVentaUpdate, db: Session = Depends(get_db)):
    linea_venta = get_linea_venta_by_id(db, linea_venta_id)
    if not linea_venta:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Linea de venta no encontrada")
    return update_linea_venta(db, linea_venta, payload)

@router.delete("/{linea_venta_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_linea_venta_endpoint(linea_venta_id: int, db: Session = Depends(get_db)):
    linea_venta = get_linea_venta_by_id(db, linea_venta_id)
    if not linea_venta:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Linea de venta no encontrada")
    delete_linea_venta(db, linea_venta)
    return None

