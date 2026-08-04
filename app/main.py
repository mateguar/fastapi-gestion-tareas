from fastapi import FastAPI

from app.database import crear_tablas
from app.routers import usuarios, tareas, actividades

app = FastAPI(
    title="Gestion de Tareas API",
    description="API RESTful para gestionar Usuarios, Tareas y Actividades. "
    "Version 2: persistencia en PostgreSQL con SQLModel.",
    version="2.0.0",
)


@app.on_event("startup")
def on_startup():
    crear_tablas()


app.include_router(usuarios.router)
app.include_router(tareas.router)
app.include_router(actividades.router)


@app.get("/", tags=["Root"])
def raiz():
    return {"mensaje": "API de gestion de tareas activa. Visita /docs para probarla."}
