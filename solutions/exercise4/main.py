from datetime import datetime

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, field_validator

app = FastAPI()

VALID_LOCATIONS = ["New York", "London", "Tokyo", "Paris", "Berlin"]


class DataRecord(BaseModel):
    identifier: int = Field(gt=0)
    timestamp: datetime
    location: str
    value: float
    description: str = Field(min_length=1)

    @field_validator("location")
    @classmethod
    def check_location(cls, location: str) -> str:
        if location not in VALID_LOCATIONS:
            raise ValueError(f"location must be one of {VALID_LOCATIONS}")
        return location

    @field_validator("description")
    @classmethod
    def check_description(cls, description: str) -> str:
        if description.strip() == "":
            raise ValueError("description cannot be only whitespace")
        return description.strip()


class DataResponse(BaseModel):
    message: str
    data: DataRecord


data_store: list[DataRecord] = []


@app.get("/")
def root():
    return {"message": "Hello world!"}


@app.get("/info")
def info():
    return {
        "name": "Data Analytics API",
        "version": "1.0",
        "description": "An API to submit and retrieve data records.",
    }


@app.post("/data", response_model=DataResponse)
def submit_data(record: DataRecord):
    data_store.append(record)
    return DataResponse(message="Data received", data=record)


@app.get("/data", response_model=list[DataRecord])
def get_all_data():
    return data_store


@app.get("/data/{identifier}", response_model=DataRecord)
def get_single_data(identifier: int):
    for record in data_store:
        if record.identifier == identifier:
            return record
    raise HTTPException(status_code=404, detail="Record not found")
