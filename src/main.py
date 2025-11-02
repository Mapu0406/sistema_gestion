from fastapi import FastAPI
from src.api.orders import router as orders_router
from src.services.timer import start_timer_background
from src.config import settings

app = FastAPI(title="SGO SLA - MVP")

app.include_router(orders_router, prefix="/orders", tags=["orders"])

@app.on_event("startup")
async def startup_event():
    # Inicia tareas background (temporizador)
    start_timer_background(app, interval_seconds=int(settings.N_SEG))

@app.get("/health", tags=["health"])
async def health():
    return {"status": "ok"}
