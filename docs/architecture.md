Breve arquitectura

- FastAPI como framework web.
- SQLAlchemy ORM para modelos.
- Alembic para migraciones (migraciones en db/migrations).
- Temporizador (background task) en src/services/timer.py que lee N_SEG y SLA_SEG desde el .env.
- Endpoints en src/api/* (orders).
