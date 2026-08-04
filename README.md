# fastapi-gestion-tareas

API RESTful desarrollada con **FastAPI** para la gestion de Usuarios, Tareas y
Actividades, como parte del Plan de Mejoramiento del Resultado de Aprendizaje
593108-04 (SENA - ADSO).

## Proceso de desarrollo

Este proyecto se desarrollo siguiendo el flujo de ramas exigido en el plan de
mejoramiento:

1. **`main`**: documentacion base (README, MER, .gitignore, requirements.txt).
2. **`v-memoria`**: Actividad 2 - API con persistencia en memoria (diccionarios de
   Python) y validacion con Pydantic. Incluye CRUD completo de Usuarios, Tareas y
   Actividades, validando que el `usuario_id` exista al crear una tarea y que la
   `tarea_id` exista al crear una actividad.
3. **`v-postgres`**: Actividad 3 - se parte de `v-memoria` y se reemplaza el
   almacenamiento en diccionarios por una base de datos PostgreSQL real, usando
   **SQLModel** como ORM (modelos con relaciones e integridad referencial nativa),
   variables de entorno para la cadena de conexion, e inyeccion de dependencias
   (`Depends(get_session)`) para abrir/cerrar la sesion en cada endpoint.

Cada fase se desarrollo en commits independientes y descriptivos dentro de su
respectiva rama (ver historial con `git log --oneline --all --graph`).

## Estructura del proyecto

```
app/
├── main.py            # Punto de entrada, arma la app y los routers
├── database.py        # Engine de SQLModel y dependencia get_session
├── models/
│   └── entidades.py   # Tablas SQLModel: Usuario, Tarea, Actividad
├── schemas/            # Esquemas Pydantic (creacion / respuesta)
│   ├── usuario.py
│   ├── tarea.py
│   └── actividad.py
└── routers/
    ├── usuarios.py
    ├── tareas.py
    └── actividades.py
```

## Modelo de datos

Ver [MER.md](./MER.md) para el diagrama Entidad-Relacion completo.

- **Usuario**: id, nombre, correo (unico).
- **Tarea**: id, nombre, descripcion, estado, porcentaje_avance, fecha_inicio,
  fecha_final, usuario_id (FK).
- **Actividad**: id, nombre, descripcion, estado, fecha, completada, tarea_id (FK).

## Instalacion y configuracion (rama `v-postgres`, version final)

### 1. Clonar el repositorio

```bash
git clone https://github.com/<tu-usuario>/fastapi-gestion-tareas.git
cd fastapi-gestion-tareas
git checkout v-postgres
```

### 2. Crear entorno virtual e instalar dependencias

```bash
python -m venv .venv
source .venv/bin/activate      # En Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Configurar la base de datos

Crea una base de datos PostgreSQL local (o usa una en la nube) y copia el archivo
de ejemplo de variables de entorno:

```bash
cp .env.example .env
```

Edita `.env` con tus credenciales reales:

```
DATABASE_URL=postgresql://usuario:password@localhost:5432/gestion_tareas
```

### 4. Ejecutar la aplicacion

```bash
uvicorn app.main:app --reload
```

Al iniciar, la app crea automaticamente las tablas en PostgreSQL (evento
`startup`). La documentacion interactiva queda disponible en:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Endpoints principales

| Metodo | Ruta | Descripcion |
|---|---|---|
| POST | `/usuarios/` | Crear usuario (correo unico) |
| GET | `/usuarios/` | Listar usuarios |
| GET | `/usuarios/{id}` | Usuario + lista de sus tareas |
| PUT | `/usuarios/{id}` | Editar usuario |
| DELETE | `/usuarios/{id}` | Eliminar usuario |
| POST | `/tareas/` | Crear tarea (valida que exista el usuario) |
| GET | `/tareas/` | Listar tareas (incluye el usuario dueno) |
| PUT | `/tareas/{id}` | Editar tarea |
| DELETE | `/tareas/{id}` | Eliminar tarea |
| POST | `/tareas/{id}/actividades/` | Crear actividad en una tarea (valida que exista) |
| GET | `/tareas/{id}/actividades/` | Listar actividades de una tarea |
| PUT/PATCH | `/actividades/{id}` | Editar actividad / alternar `completada` |
| DELETE | `/actividades/{id}` | Eliminar actividad |

## Probar la version en memoria (rama `v-memoria`)

```bash
git checkout v-memoria
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Esta version no requiere base de datos: los datos se guardan en diccionarios de
Python mientras el servidor esta corriendo.
