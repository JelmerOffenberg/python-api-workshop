# Exercise 5: SQLite database with SQLModel

from fastapi import FastAPI
from sqlmodel import Field, SQLModel, create_engine, Session, select
from datetime import datetime
from typing import Optional

# Database setup
DATABASE_URL = "sqlite:///./data.db"
engine = create_engine(DATABASE_URL, echo=True)

# SQLModel that works as both Pydantic and database model
class DataRecord(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    identifier: int = Field(index=True)
    timestamp: datetime
    location: str
    value: float
    description: str

# Create tables
SQLModel.metadata.create_all(engine)

app = FastAPI()

@app.post("/data")
def submit_data(data: DataRecord):
    with Session(engine) as session:
        session.add(data)
        session.commit()
        session.refresh(data)
        return data

@app.get("/data")
def get_all_data():
    with Session(engine) as session:
        statement = select(DataRecord)
        results = session.exec(statement).all()
        return results

@app.post("/predict")
def predict(data: DataRecord):
    # Simple threshold logic
    if data.value > 100 and data.location in ["New York", "London"]:
        return {"risk_level": "high"}
    return {"risk_level": "low"}
