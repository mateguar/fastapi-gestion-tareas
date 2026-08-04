from pydantic import BaseModel, EmailStr


class UsuarioCreate(BaseModel):
    """Esquema usado al crear un usuario."""
    nombre: str
    correo: EmailStr


class UsuarioResponse(BaseModel):
    """Esquema usado al devolver un usuario."""
    id: int
    nombre: str
    correo: EmailStr

    class Config:
        from_attributes = True
