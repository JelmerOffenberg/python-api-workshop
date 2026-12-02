from datetime import datetime

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


class DataRecord(BaseModel):
    identifier: int
    timestamp: datetime
    location: str
    value: float
    description: str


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
