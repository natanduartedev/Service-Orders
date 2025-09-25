from pydantic import BaseModel
from datetime import date
from typing import Optional

class ServiceOrder(BaseModel):
    id: int
    order_number: int
    name: str
    phone: str
    description: str
    price: float
    is_delivered: bool
    is_canceled: bool
    dt_entry: date
    dt_estimated_deliver: Optional[date] = None
    dt_real_deliver: Optional[date] = None