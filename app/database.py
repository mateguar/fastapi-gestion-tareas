"""
Persistencia en memoria (Actividad 2).

Simula las tres tablas del anexo técnico usando diccionarios de Python.
Cada diccionario usa el id del registro como llave para acceso O(1).
También se llevan contadores independientes para autoincrementar los ids.
"""

usuarios_db: dict = {}
tareas_db: dict = {}
actividades_db: dict = {}

contadores = {"usuario": 0, "tarea": 0, "actividad": 0}


def siguiente_id(entidad: str) -> int:
    contadores[entidad] += 1
    return contadores[entidad]
