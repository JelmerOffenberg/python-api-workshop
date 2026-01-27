# Advanced Exercise 2: API Key Authentication

from fastapi import FastAPI, Header, HTTPException, Depends
from pydantic import BaseModel

app = FastAPI()

# Valid API keys
VALID_API_KEYS = {"dev-key-123", "prod-key-456"}

# Authentication dependency
def verify_api_key(x_api_key: str = Header(...)):
    if x_api_key not in VALID_API_KEYS:
        raise HTTPException(status_code=401, detail="Invalid or missing API key")
    return x_api_key

class DataModel(BaseModel):
    name: str
    value: float

# In-memory storage
data_store = []

# Public endpoints (no authentication)
@app.get("/")
def root():
    return {"message": "Hello world!"}

@app.get("/info")
def info():
    return {"name": "Secure API", "version": "1.0"}

# Protected endpoints (require authentication)
@app.post("/data", dependencies=[Depends(verify_api_key)])
def submit_data(data: DataModel):
    data_store.append(data.model_dump())
    return {"message": "Data saved", "data": data}

@app.get("/data", dependencies=[Depends(verify_api_key)])
def get_data():
    return data_store

@app.post("/predict", dependencies=[Depends(verify_api_key)])
def predict(data: DataModel):
    if data.value > 100:
        return {"risk_level": "high"}
    return {"risk_level": "low"}
