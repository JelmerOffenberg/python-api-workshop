# Complete solution combining all exercises

from fastapi import FastAPI, Header, HTTPException, Depends
from sqlmodel import Field, SQLModel, create_engine, Session, select
from pydantic import BaseModel, field_validator
from datetime import datetime
from typing import Optional
import pickle

# Database setup
DATABASE_URL = "sqlite:///./data.db"
engine = create_engine(DATABASE_URL)

# SQLModel
class DataRecord(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    identifier: int = Field(index=True)
    timestamp: datetime
    location: str
    value: float
    description: str

# Valid locations
VALID_LOCATIONS = ["New York", "London", "Tokyo", "Paris", "Berlin"]

# Input model with validation
class DataInput(BaseModel):
    identifier: int
    timestamp: datetime
    location: str
    value: float
    description: str

    @field_validator('identifier')
    def identifier_positive(cls, v):
        if v <= 0:
            raise ValueError('identifier must be positive')
        return v

    @field_validator('description')
    def description_not_empty(cls, v):
        if not v.strip():
            raise ValueError('description cannot be empty')
        return v

    @field_validator('location')
    def location_valid(cls, v):
        if v not in VALID_LOCATIONS:
            raise ValueError(f'location must be one of {VALID_LOCATIONS}')
        return v

    @field_validator('value')
    def value_non_negative(cls, v):
        if v < 0:
            raise ValueError('value must be non-negative')
        return v

# Create tables
SQLModel.metadata.create_all(engine)

# Load ML model
try:
    with open('model.pkl', 'rb') as f:
        model_data = pickle.load(f)
        ml_model = model_data['model']
        location_mapping = model_data['location_mapping']
except FileNotFoundError:
    ml_model = None
    location_mapping = None

app = FastAPI(title="Complete Data Analytics API", version="1.0")

# Cache
cache = {}

# API Keys
VALID_API_KEYS = {"dev-key-123", "prod-key-456"}

def verify_api_key(x_api_key: str = Header(...)):
    if x_api_key not in VALID_API_KEYS:
        raise HTTPException(status_code=401, detail="Invalid API key")
    return x_api_key

# Public endpoints
@app.get("/")
def root():
    return {"message": "Hello world!"}

@app.get("/info")
def info():
    return {
        "name": "Complete Data Analytics API",
        "version": "1.0",
        "description": "API with validation, database, caching, and ML"
    }

# Protected endpoints
@app.post("/data", dependencies=[Depends(verify_api_key)])
def submit_data(data: DataInput):
    with Session(engine) as session:
        db_record = DataRecord(**data.model_dump())
        session.add(db_record)
        session.commit()
        session.refresh(db_record)
        cache.clear()  # Invalidate cache
        return db_record

@app.get("/data", dependencies=[Depends(verify_api_key)])
def get_all_data():
    if "all_data" in cache:
        return cache["all_data"]

    with Session(engine) as session:
        statement = select(DataRecord)
        results = session.exec(statement).all()
        cache["all_data"] = results
        return results

@app.post("/predict", dependencies=[Depends(verify_api_key)])
def predict(location: str, value: float):
    if ml_model and location_mapping:
        # Use ML model
        location_encoded = location_mapping.get(location, 0)
        features = [[location_encoded, value]]
        prediction = ml_model.predict(features)[0]
        probability = ml_model.predict_proba(features)[0]
        risk_level = "high_risk" if prediction == 1 else "low_risk"
        confidence = float(max(probability))
        return {"prediction": risk_level, "confidence": confidence}
    else:
        # Fallback to simple logic
        if value > 100 and location in ["New York", "London"]:
            return {"risk_level": "high"}
        return {"risk_level": "low"}
