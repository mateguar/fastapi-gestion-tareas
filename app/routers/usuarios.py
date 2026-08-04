from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select

from app.database import get_session
from app.models.entidades import Usuario
from app.schemas.usuario import UsuarioCreate, UsuarioResponse
from app.schemas.tarea import UsuarioConTareas

router = APIRouter(prefix="/usuarios", tags=["Usuarios"])


@router.post("/", response_model=UsuarioResponse, status_code=status.HTTP_201_CREATED)
def crear_usuario(usuario: UsuarioCreate, session: Session = Depends(get_session)):
    existente = session.exec(
        select(Usuario).where(Usuario.correo == usuario.correo)
    ).first()
    if existente:
        raise HTTPException(status_code=400, detail="El correo ya esta registrado")

    nuevo = Usuario(**usuario.model_dump())
    session.add(nuevo)
    session.commit()
    session.refresh(nuevo)
    return nuevo


@router.get("/", response_model=List[UsuarioResponse])
def listar_usuarios(session: Session = Depends(get_session)):
    return session.exec(select(Usuario)).all()


@router.get("/{usuario_id}", response_model=UsuarioConTareas)
def obtener_usuario(usuario_id: int, session: Session = Depends(get_session)):
    """Muestra el usuario junto con la lista de tareas que posee."""
    usuario = session.get(Usuario, usuario_id)
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return usuario


@router.put("/{usuario_id}", response_model=UsuarioResponse)
def editar_usuario(
    usuario_id: int, datos: UsuarioCreate, session: Session = Depends(get_session)
):
    usuario = session.get(Usuario, usuario_id)
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    duplicado = session.exec(
        select(Usuario).where(Usuario.correo == datos.correo, Usuario.id != usuario_id)
    ).first()
    if duplicado:
        raise HTTPException(status_code=400, detail="El correo ya esta registrado")

    usuario.nombre = datos.nombre
    usuario.correo = datos.correo
    session.add(usuario)
    session.commit()
    session.refresh(usuario)
    return usuario


@router.delete("/{usuario_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_usuario(usuario_id: int, session: Session = Depends(get_session)):
    usuario = session.get(Usuario, usuario_id)
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    session.delete(usuario)
    session.commit()
    return None
