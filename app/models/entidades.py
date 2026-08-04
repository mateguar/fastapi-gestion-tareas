from datetime import date
from typing import List, Optional

from sqlmodel import SQLModel, Field, Relationship


class Usuario(SQLModel, table=True):
    __tablename__ = "usuarios"

    id: Optional[int] = Field(default=None, primary_key=True)
    nombre: str
    correo: str = Field(unique=True, index=True)

    tareas: List["Tarea"] = Relationship(back_populates="usuario")


class Tarea(SQLModel, table=True):
    __tablename__ = "tareas"

    id: Optional[int] = Field(default=None, primary_key=True)
    nombre: str
    descripcion: str
    estado: str = "pendiente"
    porcentaje_avance: float = 0.0
    fecha_inicio: date
    fecha_final: date

    usuario_id: int = Field(foreign_key="usuarios.id")
    usuario: Optional[Usuario] = Relationship(back_populates="tareas")

    actividades: List["Actividad"] = Relationship(back_populates="tarea")


class Actividad(SQLModel, table=True):
    __tablename__ = "actividades"

    id: Optional[int] = Field(default=None, primary_key=True)
    nombre: str
    descripcion: str
    estado: str = "pendiente"
    fecha: date
    completada: bool = False

    tarea_id: int = Field(foreign_key="tareas.id")
    tarea: Optional[Tarea] = Relationship(back_populates="actividades")
