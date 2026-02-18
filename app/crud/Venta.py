# app/crud/Venta.py

from decimal import Decimal

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.Producto import Producto
from app.models.Ventas import Venta
from app.schemas.Venta_schema import VentaCreate, VentaUpdate
from app.schemas.LineaVenta_schemas import LineaVentaCreate
from app.crud.Usuario import get_usuario_by_id
from app.crud.LineaVenta import create_linea_venta


def create_venta(db: Session, payload: VentaCreate) -> Venta:
    # 1) Validar usuario
    usuario = get_usuario_by_id(db, payload.usuario_id)
    if not usuario:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuario no encontrado"
        )

    # 2) Validar TODOS los items + calcular total con precio real de DB
    total = Decimal("0.00")
    items_db: list[tuple[Producto, int, Decimal]] = []  # (producto, cantidad, precio_unitario)

    for item in payload.items:
        producto = db.query(Producto).filter(Producto.id == item.producto_id).first()
        if producto is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Producto {item.producto_id} no encontrado"
            )

        if producto.stock < item.cantidad:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Stock insuficiente para producto {item.producto_id} (stock={producto.stock}, pedido={item.cantidad})"
            )

        precio_unitario = Decimal(str(producto.precio))  # precio desde DB
        total += precio_unitario * Decimal(item.cantidad)
        items_db.append((producto, item.cantidad, precio_unitario))

    # 3) Crear venta (sin commit aún)
    nueva_venta = Venta(usuario_id=payload.usuario_id, total=total)
    db.add(nueva_venta)
    db.flush()  # consigue nueva_venta.id sin commit

    # 4) Descontar stock + crear líneas
    for producto, cantidad, precio_unitario in items_db:
        producto.stock -= cantidad  # SQLAlchemy lo trackea (UPDATE al commit)

        linea_payload = LineaVentaCreate(
            venta_id=nueva_venta.id,
            producto_id=producto.id,
            cantidad=cantidad,
            precio_unitario=precio_unitario,
        )
        create_linea_venta(db, linea_payload)

    # 5) Commit único (todo o nada)
    db.commit()
    db.refresh(nueva_venta)
    return nueva_venta


def get_ventas(db: Session) -> list[Venta]:
    return db.query(Venta).order_by(Venta.id.asc()).all()


def get_venta_by_id(db: Session, venta_id: int) -> Venta | None:
    return db.query(Venta).filter(Venta.id == venta_id).first()


def update_venta(db: Session, venta: Venta, payload: VentaUpdate) -> Venta:
    data = payload.model_dump(exclude_unset=True)
    if "total" in data and data["total"] is not None:
        data["total"] = Decimal(str(data["total"]))

    for campo, valor in data.items():
        setattr(venta, campo, valor)

    db.commit()
    db.refresh(venta)
    return venta


def delete_venta(db: Session, venta: Venta) -> None:
    db.delete(venta)
    db.commit()
    return None
