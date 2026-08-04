from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select

from app.database import get_session
from app.models.entidades import Actividad, Tarea
from app.schemas.actividad import ActividadCreate, ActividadUpdate, ActividadResponse

router = APIRouter(tags=["Actividades"])


@router.post(
    "/tareas/{tarea_id}/actividades/",
    response_model=ActividadResponse,
    status_code=status.HTTP_201_CREATED,
)
def crear_actividad(
    tarea_id: int, actividad: ActividadCreate, session: Session = Depends(get_session)
):
    tarea = session.get(Tarea, tarea_id)
    if not tarea:
        raise HTTPException(status_code=404, detail="La tarea indicada no existe")

    nueva = Actividad(tarea_id=tarea_id, **actividad.model_dump())
    session.add(nueva)
    session.commit()
    session.refresh(nueva)
    return nueva


@router.get("/tareas/{tarea_id}/actividades/", response_model=List[ActividadResponse])
def listar_actividades_de_tarea(tarea_id: int, session: Session = Depends(get_session)):
    tarea = session.get(Tarea, tarea_id)
    if not tarea:
        raise HTTPException(status_code=404, detail="La tarea indicada no existe")
    return session.exec(select(Actividad).where(Actividad.tarea_id == tarea_id)).all()


@router.get("/actividades/", response_model=List[ActividadResponse])
def listar_actividades(session: Session = Depends(get_session)):
    return session.exec(select(Actividad)).all()


@router.get("/actividades/{actividad_id}", response_model=ActividadResponse)
def obtener_actividad(actividad_id: int, session: Session = Depends(get_session)):
    actividad = session.get(Actividad, actividad_id)
    if not actividad:
        raise HTTPException(status_code=404, detail="Actividad no encontrada")
    return actividad


@router.put("/actividades/{actividad_id}", response_model=ActividadResponse)
@router.patch("/actividades/{actividad_id}", response_model=ActividadResponse)
def editar_actividad(
    actividad_id: int, cambios: ActividadUpdate, session: Session = Depends(get_session)
):
    """Permite editar cualquier campo, incluyendo alternar `completada`
    entre True y False."""
    actividad = session.get(Actividad, actividad_id)
    if not actividad:
        raise HTTPException(status_code=404, detail="Actividad no encontrada")

    datos = cambios.model_dump(exclude_unset=True)
    for campo, valor in datos.items():
        setattr(actividad, campo, valor)

    session.add(actividad)
    session.commit()
    session.refresh(actividad)
    return actividad


@router.delete("/actividades/{actividad_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_actividad(actividad_id: int, session: Session = Depends(get_session)):
    actividad = session.get(Actividad, actividad_id)
    if not actividad:
        raise HTTPException(status_code=404, detail="Actividad no encontrada")
    session.delete(actividad)
    session.commit()
    return None
