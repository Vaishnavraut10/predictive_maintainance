from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional
import uuid

class MachineCreate(BaseModel):
    name: str
    type: str
    location: str
    installation_date: str
    status: Optional[str] = "Active"
    latitude: Optional[float] = 0.0
    longitude: Optional[float] = 0.0

class MachineResponse(BaseModel):
    machine_id: str
    name: str
    type: str
    location: str
    installation_date: str
    status: str
    latitude: float
    longitude: float
    created_at: datetime
