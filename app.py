from fastapi import FastAPI
import math

app = FastAPI()

@app.post("/predict")
def predict(data: dict):
    avg_7 = data["avg_7"]
    avg_14 = data["avg_14"]

    daily_prediction = (0.6 * avg_7) + (0.4 * avg_14)
    predicted_demand = math.ceil(daily_prediction * 7)

    return {
        "predicted_demand": predicted_demand
    }
