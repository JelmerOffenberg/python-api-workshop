# Exercise 6: Cache system

from fastapi import FastAPI
from sqlmodel import Field, SQLModel, create_engine, Session, select
from datetime import datetime
from typing import Optional

# Database setup
DATABASE_URL = "sqlite:///./data.db"
engine = create_engine(DATABASE_URL, echo=True)

class DataRecord(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    identifier: int = Field(index=True)
    timestamp: datetime
    location: str
    value: float
    description: str

SQLModel.metadata.create_all(engine)

app = FastAPI()

# Simple in-memory cache
cache = {}

@app.post("/data")
def submit_data(data: DataRecord):
    with Session(engine) as session:
        session.add(data)
        session.commit()
        session.refresh(data)
        # Invalidate cache when new data is added
        cache.clear()
        return data

@app.get("/data")
def get_all_data():
    # Check cache first
    if "all_data" in cache:
        print("Returning from cache")
        return cache["all_data"]

    # Query database if not in cache
    print("Querying database")
    with Session(engine) as session:
        statement = select(DataRecord)
        results = session.exec(statement).all()
        # Store in cache
        cache["all_data"] = results
        return results
