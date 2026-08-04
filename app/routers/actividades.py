from typing import List
from fastapi import APIRouter, HTTPException, status

from app.database import actividades_db, tareas_db, siguiente_id
from app.schemas.actividad import ActividadCreate, ActividadUpdate, ActividadResponse

router = APIRouter(tags=["Actividades"])


@router.post(
    "/tareas/{tarea_id}/actividades/",
    response_model=ActividadResponse,
    status_code=status.HTTP_201_CREATED,
)
def crear_actividad(tarea_id: int, actividad: ActividadCreate):
    # Validar que la tarea exista
    if tarea_id not in tareas_db:
        raise HTTPException(status_code=404, detail="La tarea indicada no existe")

    nuevo_id = siguiente_id("actividad")
    registro = {"id": nuevo_id, "tarea_id": tarea_id, **actividad.model_dump()}
    actividades_db[nuevo_id] = registro
    return registro


@router.get("/tareas/{tarea_id}/actividades/", response_model=List[ActividadResponse])
def listar_actividades_de_tarea(tarea_id: int):
    if tarea_id not in tareas_db:
        raise HTTPException(status_code=404, detail="La tarea indicada no existe")
    return [a for a in actividades_db.values() if a["tarea_id"] == tarea_id]


@router.get("/actividades/", response_model=List[ActividadResponse])
def listar_actividades():
    return list(actividades_db.values())


@router.get("/actividades/{actividad_id}", response_model=ActividadResponse)
def obtener_actividad(actividad_id: int):
    actividad = actividades_db.get(actividad_id)
    if not actividad:
        raise HTTPException(status_code=404, detail="Actividad no encontrada")
    return actividad


@router.put("/actividades/{actividad_id}", response_model=ActividadResponse)
@router.patch("/actividades/{actividad_id}", response_model=ActividadResponse)
def editar_actividad(actividad_id: int, cambios: ActividadUpdate):
    """Permite editar cualquier campo, incluyendo alternar `completada`
    entre True y False."""
    if actividad_id not in actividades_db:
        raise HTTPException(status_code=404, detail="Actividad no encontrada")

    datos = cambios.model_dump(exclude_unset=True)
    actividades_db[actividad_id].update(datos)
    return actividades_db[actividad_id]


@router.delete("/actividades/{actividad_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_actividad(actividad_id: int):
    if actividad_id not in actividades_db:
        raise HTTPException(status_code=404, detail="Actividad no encontrada")
    del actividades_db[actividad_id]
    return None
