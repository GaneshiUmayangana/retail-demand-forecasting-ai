
import os
import secrets

from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel, Field

from src.inference import predict_demand

app = FastAPI(title="Retail Demand Forecast API")

API_KEY = os.getenv("API_KEY", "local-demo-key")

class ForecastRequest(BaseModel):
    sku: str
    store: str
    price: float = Field(gt=0)
    discount: float = Field(ge=0, le=100)
    lag_7: float = Field(ge=0)
    lag_28: float = Field(ge=0)
    day_of_week: int = Field(ge=0, le=6)

@app.post("/predict")
def predict(
    request: ForecastRequest,
    x_api_key: str = Header(default="")
):
    if not secrets.compare_digest(x_api_key, API_KEY):
        raise HTTPException(
            status_code=401,
            detail="Invalid API key"
        )

    prediction = predict_demand(
        request.price,
        request.discount,
        request.lag_7,
        request.lag_28,
        request.day_of_week
    )

    return {
        "sku": request.sku,
        "store": request.store,
        "predicted_demand": round(prediction, 2)
    }

@app.get("/")
def home():
    return {"message": "Retail Forecast API is running"}
