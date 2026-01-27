# Exercise 3: Pydantic validation

from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime

app = FastAPI()

# Pydantic model for input
class DataModel(BaseModel):
    identifier: int
    timestamp: datetime
    location: str
    value: float
    description: str

# Pydantic model for response
class DataResponse(BaseModel):
    identifier: int
    timestamp: datetime
    location: str
    value: float
    description: str
    message: str

# In-memory storage
data_store = []

@app.post("/data", response_model=DataResponse)
def submit_data(data: DataModel):
    data_store.append(data.model_dump())
    return {**data.model_dump(), "message": "Data saved successfully"}

@app.get("/data")
def get_all_data():
    return data_store
