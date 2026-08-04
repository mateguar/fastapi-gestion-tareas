from typing import List
from fastapi import APIRouter, HTTPException, status

from app.database import tareas_db, usuarios_db, siguiente_id
from app.schemas.tarea import TareaCreate, TareaUpdate, TareaResponse, TareaConUsuario

router = APIRouter(prefix="/tareas", tags=["Tareas"])


@router.post("/", response_model=TareaResponse, status_code=status.HTTP_201_CREATED)
def crear_tarea(tarea: TareaCreate):
    # Validar en memoria que el usuario_id exista
    if tarea.usuario_id not in usuarios_db:
        raise HTTPException(status_code=404, detail="El usuario indicado no existe")

    nuevo_id = siguiente_id("tarea")
    registro = {"id": nuevo_id, **tarea.model_dump()}
    tareas_db[nuevo_id] = registro
    return registro


@router.get("/", response_model=List[TareaConUsuario])
def listar_tareas():
    """Lista todas las tareas mostrando también el usuario dueño de cada una."""
    resultado = []
    for t in tareas_db.values():
        usuario = usuarios_db.get(t["usuario_id"])
        resultado.append({**t, "usuario": usuario})
    return resultado


@router.get("/{tarea_id}", response_model=TareaConUsuario)
def obtener_tarea(tarea_id: int):
    tarea = tareas_db.get(tarea_id)
    if not tarea:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    usuario = usuarios_db.get(tarea["usuario_id"])
    return {**tarea, "usuario": usuario}


@router.put("/{tarea_id}", response_model=TareaResponse)
def editar_tarea(tarea_id: int, cambios: TareaUpdate):
    if tarea_id not in tareas_db:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")

    datos = cambios.model_dump(exclude_unset=True)
    tareas_db[tarea_id].update(datos)
    return tareas_db[tarea_id]


@router.delete("/{tarea_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_tarea(tarea_id: int):
    if tarea_id not in tareas_db:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    del tareas_db[tarea_id]
    return None
