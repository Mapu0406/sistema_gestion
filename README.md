Sistema de Gestión y Enrutamiento de Órdenes Multiárea con Temporizador (MVP)

Resumen
Proyecto MVP para recibir órdenes de trabajo multiárea, medir tiempos en segundos (SLA) y mantener trazabilidad. Stack: Python + FastAPI, PostgreSQL, SQLAlchemy, Alembic. CI: GitHub Actions.

Requisitos
1. Python 3.10+
2. PostgreSQL (local o remoto)
3. git y opcional: gh (GitHub CLI), Docker (opcional)

Variables de entorno
Copia `.env.example` a `.env` y ajusta los valores.

Pasos rápidos para ejecutar (≤5 pasos)
1. Clona / crea la carpeta local y coloca los archivos (o usa `git clone` si ya creaste repo).
2. Crear y activar entorno virtual:
   python -m venv .venv
   source .venv/bin/activate    # Windows: .venv\Scripts\activate
3. Instalar dependencias:
   pip install -r requirements.txt
4. Configurar .env (copia .env.example → .env) y crear la BD PostgreSQL indicada.
5. Ejecutar migraciones (si usas alembic):
   alembic upgrade head
6. Levantar la app:
   uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
   Abrir: http://127.0.0.1:8000/docs

Cómo subir a GitHub (resumen)
- Inicializar git, commit inicial y luego crear repo en GitHub (ver comandos al final del README/este mensaje).

Estructura clave
- src/: código de la aplicación (API, modelos, servicios).
- db/migrations/: migraciones Alembic.
- docs/: diagramas y decisiones de arquitectura.
- tests/: pruebas unitarias.

Notas
- Estados en español y mayúsculas: NUEVA, ASIGNADA, EN_PROGRESO, PENDIENTE, COMPLETADA, CERRADA_SIN_SOLUCIÓN, VENCIDA.
- N_SEG y SLA_SEG en .env controlan el temporizador y SLA por defecto (en segundos).
