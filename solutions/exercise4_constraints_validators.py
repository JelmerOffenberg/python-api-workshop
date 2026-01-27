# Exercise 4: Pydantic constraints and validators

from fastapi import FastAPI
from pydantic import BaseModel, field_validator
from datetime import datetime

app = FastAPI()

# Valid locations list
VALID_LOCATIONS = ["New York", "London", "Tokyo", "Paris", "Berlin"]

class DataModel(BaseModel):
    identifier: int
    timestamp: datetime
    location: str
    value: float
    description: str

    @field_validator('identifier')
    def identifier_must_be_positive(cls, v):
        if v <= 0:
            raise ValueError('identifier must be positive')
        return v

    @field_validator('description')
    def description_not_empty(cls, v):
        if not v or v.strip() == "":
            raise ValueError('description cannot be empty')
        return v

    @field_validator('location')
    def location_must_be_valid(cls, v):
        if v not in VALID_LOCATIONS:
            raise ValueError(f'location must be one of {VALID_LOCATIONS}')
        return v

    @field_validator('value')
    def value_must_be_non_negative(cls, v):
        if v < 0:
            raise ValueError('value must be non-negative')
        return v

# In-memory storage
data_store = []

@app.post("/data")
def submit_data(data: DataModel):
    data_store.append(data.model_dump())
    return {"message": "Data saved successfully", "data": data}

@app.get("/data")
def get_all_data():
    return data_store
