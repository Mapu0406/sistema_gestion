from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class OrderAreaCreate(BaseModel):
    area_id: int
    assigned_to: Optional[str] = None

class OrderCreate(BaseModel):
    title: str
    description: Optional[str] = None
    creator: str
    areas: List[OrderAreaCreate]

class OrderAreaRead(BaseModel):
    id: int
    area_id: int
    assigned_to: Optional[str]
    state: str
    seconds_elapsed: int

class OrderRead(BaseModel):
    id: int
    title: str
    description: Optional[str]
    creator: str
    created_at: datetime
    areas: List[OrderAreaRead]
