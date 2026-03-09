from fastapi import FastAPI
from pydantic import BaseModel
from src.predict import predict_churn

app = FastAPI()

class CustomerInput(BaseModel):
    payment_installments: int
    price: float
    freight_value: float
    delivery_days: float
    approval_time_hours: float
    order_month: int
    order_dayofweek: int

@app.get("/")
def home():
    return {"message": "Customer churn API running"}

@app.post("/predict")
def predict(data: CustomerInput):
    result = predict_churn(data.dict())
    return result