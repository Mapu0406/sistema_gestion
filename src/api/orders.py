from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from src import db as db_module
from src import models, schemas

router = APIRouter()

def get_db():
    db = db_module.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=schemas.OrderRead)
def create_order(payload: schemas.OrderCreate, db: Session = Depends(get_db)):
    order = models.Order(title=payload.title, description=payload.description, creator=payload.creator)
    db.add(order)
    db.flush()
    areas_objs = []
    for a in payload.areas:
        oa = models.OrderArea(order_id=order.id, area_id=a.area_id, assigned_to=a.assigned_to)
        db.add(oa)
        areas_objs.append(oa)
    db.commit()
    db.refresh(order)
    return schemas.OrderRead(
        id=order.id,
        title=order.title,
        description=order.description,
        creator=order.creator,
        created_at=order.created_at,
        areas=[schemas.OrderAreaRead(id=oa.id, area_id=oa.area_id, assigned_to=oa.assigned_to, state=oa.state.value, seconds_elapsed=oa.seconds_elapsed) for oa in order.areas]
    )

@router.get("/", response_model=List[schemas.OrderRead])
def list_orders(skip: int = 0, limit: int = 50, db: Session = Depends(get_db)):
    q = db.query(models.Order).offset(skip).limit(limit).all()
    result = []
    for order in q:
        areas = [schemas.OrderAreaRead(id=oa.id, area_id=oa.area_id, assigned_to=oa.assigned_to, state=oa.state.value, seconds_elapsed=oa.seconds_elapsed) for oa in order.areas]
        result.append(schemas.OrderRead(id=order.id, title=order.title, description=order.description, creator=order.creator, created_at=order.created_at, areas=areas))
    return result

@router.get("/{order_id}", response_model=schemas.OrderRead)
def get_order(order_id: int, db: Session = Depends(get_db)):
    order = db.query(models.Order).filter(models.Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    areas = [schemas.OrderAreaRead(id=oa.id, area_id=oa.area_id, assigned_to=oa.assigned_to, state=oa.state.value, seconds_elapsed=oa.seconds_elapsed) for oa in order.areas]
    return schemas.OrderRead(id=order.id, title=order.title, description=order.description, creator=order.creator, created_at=order.created_at, areas=areas)
