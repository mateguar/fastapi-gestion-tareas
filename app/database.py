"""
Persistencia en PostgreSQL (Actividad 3).

Reemplaza la simulacion en memoria de la v-memoria por una base de datos real,
usando SQLModel como ORM. La URL de conexion se toma de variables de entorno
(.env) para no exponer credenciales en el codigo.
"""

import os
from dotenv import load_dotenv
from sqlmodel import SQLModel, Session, create_engine

load_dotenv()

DATABASE_URL = os.getenv(
    "DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/gestion_tareas"
)

engine = create_engine(DATABASE_URL, echo=True)


def crear_tablas():
    """Crea las tablas en la base de datos si no existen."""
    SQLModel.metadata.create_all(engine)


def get_session():
    """Dependencia de FastAPI: abre una sesion y la cierra al terminar la peticion."""
    with Session(engine) as session:
        yield session
