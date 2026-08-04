from datetime import date
from typing import Optional
from pydantic import BaseModel


class ActividadCreate(BaseModel):
    """Esquema usado al crear una actividad dentro de una tarea."""
    nombre: str
    descripcion: str
    estado: str = "pendiente"
    fecha: date
    completada: bool = False


class ActividadUpdate(BaseModel):
    """Esquema usado al editar una actividad."""
    nombre: Optional[str] = None
    descripcion: Optional[str] = None
    estado: Optional[str] = None
    fecha: Optional[date] = None
    completada: Optional[bool] = None


class ActividadResponse(BaseModel):
    """Esquema usado al devolver una actividad."""
    id: int
    nombre: str
    descripcion: str
    estado: str
    fecha: date
    completada: bool
    tarea_id: int

    class Config:
        from_attributes = True
