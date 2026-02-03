from fastapi import FastAPI
from pydantic import BaseModel
import numpy as np

app = FastAPI()

class Sale(BaseModel):
    date: str
    quantity: int

class PredictRequest(BaseModel):
    product_id: str
    sales: list[Sale]

@app.post("/predict")
def predict(req: PredictRequest):
    quantities = [s.quantity for s in req.sales]
    avg = np.mean(quantities) if quantities else 0
    predicted = round(avg * 7)  # next 7 days
    return {"predicted_demand": predicted}
