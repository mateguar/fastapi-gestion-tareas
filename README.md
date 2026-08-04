# fastapi-gestion-tareas

API RESTful desarrollada con **FastAPI** para la gestión de Usuarios, Tareas y
Actividades, como parte del Plan de Mejoramiento del Resultado de Aprendizaje
593108-04 (SENA - ADSO).

## Proceso de desarrollo

Este proyecto se desarrolló siguiendo el flujo de ramas exigido en el plan de
mejoramiento:

1. **`main`**: documentación base (README, MER, .gitignore, requirements.txt).
2. **`v-memoria`**: Actividad 2 — API con persistencia en memoria (diccionarios/listas
   de Python) y validación con Pydantic.
3. **`v-postgres`**: Actividad 3 — migración de la persistencia a PostgreSQL usando
   SQLModel como ORM, variables de entorno e inyección de dependencias.

Cada fase se desarrolló en commits independientes y descriptivos dentro de su
respectiva rama, y la versión final se documenta en detalle más abajo (sección
de instalación) una vez completada la migración a PostgreSQL.

## Estructura del proyecto (se completa en v-memoria / v-postgres)

```
app/
├── main.py
├── database.py
├── models/
├── schemas/
└── routers/
```

## Diagrama Entidad-Relación

Ver [MER.md](./MER.md).
