# app/core/db.py

import os

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

# 1) Dirección (URL) de la base de datos.
#    Ejemplo (local): postgresql://usuario:password@localhost:5432/mi_base
DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL no configurada en variables de entorno")

# 2) Engine: "motor" que sabe conectarse a PostgreSQL y administrar conexiones (pool).
engine = create_engine(DATABASE_URL)

# 3) SessionLocal: fábrica de sesiones (NO es una sesión).
#    Cada request que necesite DB recibirá una Session creada por SessionLocal().
SessionLocal = sessionmaker(
    bind=engine,
    autocommit=False,
    autoflush=False,
)

# 4) Base: clase madre para tus models (declara tablas).
class Base(DeclarativeBase):
    pass

# 5) get_db: dependencia para FastAPI.
#    Crea una sesión, la presta al endpoint (yield) y la cierra siempre al final.
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
