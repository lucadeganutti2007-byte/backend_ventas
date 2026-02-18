import base64
import hashlib
import secrets

from sqlalchemy.orm import Session
from app.models.Usuarios import Usuario  
from app.schemas.Usuario_schema import UsuarioCreate, UsuarioUpdate

try:
    import bcrypt
except ImportError:
    bcrypt = None


def hash_password(password: str) -> str:
    if bcrypt:
        hashed = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())
        return hashed.decode("utf-8")

    iterations = 390000
    salt = secrets.token_bytes(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, iterations)
    salt_b64 = base64.b64encode(salt).decode("utf-8")
    digest_b64 = base64.b64encode(digest).decode("utf-8")
    return f"pbkdf2_sha256${iterations}${salt_b64}${digest_b64}"

def create_usuario(db: Session, payload: UsuarioCreate) -> Usuario:
    nuevo = Usuario(
        nombre=payload.nombre,
        email=payload.email,
        password=hash_password(payload.password),
        rol=payload.rol,
    )
    db.add(nuevo) #lo agrega en el carrito(espera que se confirme la compra)
    db.commit() #confirma la compra
    db.refresh(nuevo) #actualiza el objeto con los datos de la base de datos (como el id generado)
    return nuevo

def get_usuarios(db: Session) -> list[Usuario]:
    return db.query(Usuario).order_by(Usuario.id.asc()).all() #trae todos los productos ordenados por id de forma ascendente

def get_usuario_by_id(db: Session, usuario_id: int) -> Usuario | None:
    return db.query(Usuario).filter(Usuario.id == usuario_id).first()

def update_usuario(db: Session, usuario: Usuario, payload: UsuarioUpdate) -> Usuario:
    data = payload.model_dump(exclude_unset=True)
    if "password" in data and data["password"]:
        data["password"] = hash_password(data["password"])

    for campo, valor in data.items():
        setattr(usuario, campo, valor)

    db.commit()
    db.refresh(usuario)
    return usuario

def delete_usuario(db: Session, usuario: Usuario) -> None:
    db.delete(usuario)
    db.commit()
    return None

def get_usuario_by_email(db: Session, email: str) -> Usuario | None:
    return db.query(Usuario).filter(Usuario.email == email).first()



