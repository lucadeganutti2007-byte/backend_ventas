from sqlalchemy.orm import Session
from app.models.LineaVenta import LineaVenta
from app.schemas.LineaVenta_schemas import LineaVentaCreate, LineaVentaUpdate


def create_linea_venta(db: Session, payload: LineaVentaCreate) -> LineaVenta:
    nuevo = LineaVenta(**payload.model_dump())
    db.add(nuevo)
    db.flush()
    return nuevo

def get_lineas_venta(db: Session) -> list[LineaVenta]:
    return db.query(LineaVenta).order_by(LineaVenta.id.asc()).all()

def get_linea_venta_by_id(db: Session, linea_venta_id: int) -> LineaVenta | None:
    return db.query(LineaVenta).filter(LineaVenta.id == linea_venta_id).first()

def update_linea_venta(db: Session, linea_venta: LineaVenta, payload: LineaVentaUpdate) -> LineaVenta:
    data = payload.model_dump(exclude_unset=True)
    for campo, valor in data.items():
        setattr(linea_venta, campo, valor)

    db.commit()
    db.refresh(linea_venta)
    return linea_venta

def delete_linea_venta(db: Session, linea_venta: LineaVenta) -> None:
    db.delete(linea_venta)
    db.commit()
    return None

