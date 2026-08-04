# Diagrama de Entidad-Relación (MER)

Este diagrama representa la estructura de datos definida en el anexo técnico del
plan de mejoramiento: **Usuarios**, **Tareas** y **Actividades**.

```mermaid
erDiagram
    USUARIO ||--o{ TAREA : "posee"
    TAREA ||--o{ ACTIVIDAD : "contiene"

    USUARIO {
        int id PK
        string nombre
        string correo UK
    }

    TAREA {
        int id PK
        string nombre
        string descripcion
        string estado
        float porcentaje_avance
        date fecha_inicio
        date fecha_final
        int usuario_id FK
    }

    ACTIVIDAD {
        int id PK
        string nombre
        string descripcion
        string estado
        date fecha
        bool completada
        int tarea_id FK
    }
```

## Relaciones

- Un **Usuario** puede tener muchas **Tareas** (1:N).
- Una **Tarea** puede tener muchas **Actividades** (1:N).
- El campo `correo` de Usuario es **único**.
- `usuario_id` en Tarea y `tarea_id` en Actividad son llaves foráneas que garantizan
  la integridad referencial.
