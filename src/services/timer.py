import threading
from src.db import SessionLocal
from src import models
from src.config import settings

def _tick_once():
    db = SessionLocal()
    try:
        sla = int(settings.SLA_SEG)
        order_areas = db.query(models.OrderArea).all()
        for oa in order_areas:
            oa.seconds_elapsed = (oa.seconds_elapsed or 0) + int(settings.N_SEG)
            if oa.seconds_elapsed >= sla and oa.state not in (models.PartialState.COMPLETADA, models.PartialState.CERRADA_SIN_SOLUCIÓN, models.PartialState.VENCIDA):
                oa.state = models.PartialState.VENCIDA
        db.commit()
    finally:
        db.close()

def _background_loop(interval_seconds: int, stop_event: threading.Event):
    while not stop_event.wait(interval_seconds):
        _tick_once()

def start_timer_background(app, interval_seconds: int = 5):
    stop_event = threading.Event()
    thread = threading.Thread(target=_background_loop, args=(interval_seconds, stop_event), daemon=True)
    thread.start()
    app.state.timer_stop_event = stop_event
    app.state.timer_thread = thread
