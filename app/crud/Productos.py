from sqlalchemy.orm import Session
from app.models.Producto import Producto
from app.schemas.Producto_schema import ProductoCreate, ProductoOut, ProductoUpdate


def create_producto(db: Session, payload: ProductoCreate) -> Producto:
    nuevo = Producto(marca=payload.marca,modelo=payload.modelo, precio=payload.precio, descripcion=payload.descripcion,stock=payload.stock)
    db.add(nuevo) #lo agrega en el carrito(espera que se confirme la compra)
    db.commit() #confirma la compra
    db.refresh(nuevo) #actualiza el objeto con los datos de la base de datos (como el id generado)
    return nuevo


def get_productos(db: Session) -> list[Producto]:
    return db.query(Producto).order_by(Producto.id.asc()).all() #trae todos los productos ordenados por id de forma ascendente


def get_producto_by_id(db: Session, producto_id: int) -> Producto | None:
    return db.query(Producto).filter(Producto.id == producto_id).first()


def update_producto(db: Session, producto: Producto, payload: ProductoUpdate) -> Producto:
    data = payload.model_dump(exclude_unset=True)
    for campo, valor in data.items():
        setattr(producto, campo, valor)

    db.commit()
    db.refresh(producto)
    return producto
 

def delete_producto(db: Session, producto: Producto) -> None:
    db.delete(producto)
    db.commit()
    return None
