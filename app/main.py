from fastapi import FastAPI

from app.routers import usuarios, tareas, actividades

app = FastAPI(
    title="Gestión de Tareas API",
    description="API RESTful para gestionar Usuarios, Tareas y Actividades. "
    "Versión 1: persistencia en memoria.",
    version="1.0.0",
)

app.include_router(usuarios.router)
app.include_router(tareas.router)
app.include_router(actividades.router)


@app.get("/", tags=["Root"])
def raiz():
    return {"mensaje": "API de gestión de tareas activa. Visita /docs para probarla."}
