from fastapi import FastAPI
from datetime import date
from models.ServiceOrder import ServiceOrder

app = FastAPI()


@app.get("/")
async def root():
    return {"message": "Hello World", "more": 12345}

@app.get("/orders")
def read_orders():
    return {"orders": [ServiceOrder(id=1, order_number=1001, name="João", phone="123456789", description="Pedido de exemplo", price=100.0, is_delivered=False, is_canceled=False, dt_entry=date.today(), dt_estimated_deliver=date.today(), dt_real_deliver=None)]}

@app.post("/orders")
def create_order(order: ServiceOrder):
    return {"order": order}