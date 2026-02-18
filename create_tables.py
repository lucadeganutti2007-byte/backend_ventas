from app.core.db import Base, engine
from app.models.LineaVenta import LineaVenta
from app.models.Producto import Producto
from app.models.Usuarios import Usuario
from app.models.Ventas import Venta


def main():
    Base.metadata.create_all(bind=engine)
    print("Tablas creadas correctamente.")


if __name__ == "__main__":
    main()
