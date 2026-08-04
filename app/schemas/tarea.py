from datetime import date
from typing import List, Optional
from pydantic import BaseModel, Field

from app.schemas.usuario import UsuarioResponse


class TareaCreate(BaseModel):
    """Esquema usado al crear una tarea."""
    nombre: str
    descripcion: str
    estado: str = "pendiente"
    porcentaje_avance: float = Field(default=0.0, ge=0, le=100)
    fecha_inicio: date
    fecha_final: date
    usuario_id: int


class TareaUpdate(BaseModel):
    """Esquema usado al editar una tarea (todos los campos opcionales)."""
    nombre: Optional[str] = None
    descripcion: Optional[str] = None
    estado: Optional[str] = None
    porcentaje_avance: Optional[float] = Field(default=None, ge=0, le=100)
    fecha_inicio: Optional[date] = None
    fecha_final: Optional[date] = None


class TareaResponse(BaseModel):
    """Esquema usado al devolver una tarea."""
    id: int
    nombre: str
    descripcion: str
    estado: str
    porcentaje_avance: float
    fecha_inicio: date
    fecha_final: date
    usuario_id: int

    class Config:
        from_attributes = True


class TareaConUsuario(TareaResponse):
    """Tarea junto con la información del usuario dueño."""
    usuario: Optional[UsuarioResponse] = None


class UsuarioConTareas(UsuarioResponse):
    """Usuario junto con la lista de tareas que posee."""
    tareas: List[TareaResponse] = []
