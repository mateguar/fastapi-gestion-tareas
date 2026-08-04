from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select

from app.database import get_session
from app.models.entidades import Tarea, Usuario
from app.schemas.tarea import TareaCreate, TareaUpdate, TareaResponse, TareaConUsuario

router = APIRouter(prefix="/tareas", tags=["Tareas"])


@router.post("/", response_model=TareaResponse, status_code=status.HTTP_201_CREATED)
def crear_tarea(tarea: TareaCreate, session: Session = Depends(get_session)):
    # Validar que el usuario exista (la FK tambien lo garantiza a nivel de BD)
    usuario = session.get(Usuario, tarea.usuario_id)
    if not usuario:
        raise HTTPException(status_code=404, detail="El usuario indicado no existe")

    nueva = Tarea(**tarea.model_dump())
    session.add(nueva)
    session.commit()
    session.refresh(nueva)
    return nueva


@router.get("/", response_model=List[TareaConUsuario])
def listar_tareas(session: Session = Depends(get_session)):
    """Lista todas las tareas mostrando tambien el usuario dueno de cada una."""
    return session.exec(select(Tarea)).all()


@router.get("/{tarea_id}", response_model=TareaConUsuario)
def obtener_tarea(tarea_id: int, session: Session = Depends(get_session)):
    tarea = session.get(Tarea, tarea_id)
    if not tarea:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    return tarea


@router.put("/{tarea_id}", response_model=TareaResponse)
def editar_tarea(
    tarea_id: int, cambios: TareaUpdate, session: Session = Depends(get_session)
):
    tarea = session.get(Tarea, tarea_id)
    if not tarea:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")

    datos = cambios.model_dump(exclude_unset=True)
    for campo, valor in datos.items():
        setattr(tarea, campo, valor)

    session.add(tarea)
    session.commit()
    session.refresh(tarea)
    return tarea


@router.delete("/{tarea_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_tarea(tarea_id: int, session: Session = Depends(get_session)):
    tarea = session.get(Tarea, tarea_id)
    if not tarea:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    session.delete(tarea)
    session.commit()
    return None
