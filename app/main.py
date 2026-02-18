from app.routers import productos, Usuario,Venta,LineaVenta
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pathlib import Path
from dotenv import load_dotenv

env_path = Path(__file__).resolve().parents[1] / ".env"  # sube de app/ a backend_ventas/
load_dotenv(env_path)


app = FastAPI(title="API de Productos y Ventas")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500",
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(productos.router)
app.include_router(Usuario.router)
app.include_router(Venta.router)
app.include_router(LineaVenta.router)
