from typing import List
from fastapi import APIRouter, HTTPException, status

from app.database import usuarios_db, tareas_db, siguiente_id
from app.schemas.usuario import UsuarioCreate, UsuarioResponse
from app.schemas.tarea import UsuarioConTareas, TareaResponse

router = APIRouter(prefix="/usuarios", tags=["Usuarios"])


@router.post("/", response_model=UsuarioResponse, status_code=status.HTTP_201_CREATED)
def crear_usuario(usuario: UsuarioCreate):
    # Validar que el correo sea único
    for u in usuarios_db.values():
        if u["correo"] == usuario.correo:
            raise HTTPException(status_code=400, detail="El correo ya está registrado")

    nuevo_id = siguiente_id("usuario")
    registro = {"id": nuevo_id, **usuario.model_dump()}
    usuarios_db[nuevo_id] = registro
    return registro


@router.get("/", response_model=List[UsuarioResponse])
def listar_usuarios():
    return list(usuarios_db.values())


@router.get("/{usuario_id}", response_model=UsuarioConTareas)
def obtener_usuario(usuario_id: int):
    """Muestra el usuario junto con la lista de tareas que posee."""
    usuario = usuarios_db.get(usuario_id)
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    tareas = [t for t in tareas_db.values() if t["usuario_id"] == usuario_id]
    return {**usuario, "tareas": tareas}


@router.put("/{usuario_id}", response_model=UsuarioResponse)
def editar_usuario(usuario_id: int, usuario: UsuarioCreate):
    if usuario_id not in usuarios_db:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    for uid, u in usuarios_db.items():
        if u["correo"] == usuario.correo and uid != usuario_id:
            raise HTTPException(status_code=400, detail="El correo ya está registrado")

    usuarios_db[usuario_id].update(usuario.model_dump())
    return usuarios_db[usuario_id]


@router.delete("/{usuario_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_usuario(usuario_id: int):
    if usuario_id not in usuarios_db:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    del usuarios_db[usuario_id]
    return None
