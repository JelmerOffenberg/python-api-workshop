import pickle
from datetime import datetime

from fastapi import Depends, FastAPI, Header, HTTPException
from sqlmodel import Session, select

from database import DataRecord, DataRecordBase, create_db_and_tables, engine

app = FastAPI()

create_db_and_tables()

# Load the model once at startup, not on every request
with open("model.pkl", "rb") as f:
    model_data = pickle.load(f)
model = model_data["model"]
location_mapping = model_data["location_mapping"]

VALID_API_KEYS = ["dev-key-123", "prod-key-456"]

# Maps the query parameters of GET /data to the records it returned
cache = {}


def verify_api_key(x_api_key: str | None = Header(default=None)):
    if x_api_key not in VALID_API_KEYS:
        raise HTTPException(status_code=401, detail="Invalid or missing API key")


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


@app.post("/data", response_model=DataRecord, dependencies=[Depends(verify_api_key)])
def submit_data(record: DataRecordBase):
    db_record = DataRecord.model_validate(record)
    with Session(engine) as session:
        session.add(db_record)
        session.commit()
        session.refresh(db_record)
    # New data makes cached results outdated
    cache.clear()
    return db_record


@app.get("/data", response_model=list[DataRecord])
def get_all_data(
    location: str | None = None,
    since: datetime | None = None,
    offset: int = 0,
    limit: int = 100,
):
    key = (location, since, offset, limit)
    if key in cache:
        print("Cache hit:", key)
        return cache[key]

    print("Cache miss:", key)
    with Session(engine) as session:
        query = select(DataRecord)
        if location:
            query = query.where(DataRecord.location == location)
        if since:
            query = query.where(DataRecord.timestamp >= since)
        query = query.order_by(DataRecord.value).offset(offset).limit(limit)
        results = session.exec(query).all()

    cache[key] = results
    return results


@app.get("/data/{identifier}", response_model=DataRecord)
def get_single_data(identifier: int):
    with Session(engine) as session:
        record = session.get(DataRecord, identifier)
        if record is None:
            raise HTTPException(status_code=404, detail="Record not found")
        return record


@app.post("/predict", dependencies=[Depends(verify_api_key)])
def predict(record: DataRecordBase):
    # The location validator only accepts locations the model was trained on
    features = [[location_mapping[record.location], record.value]]
    prediction = model.predict(features)[0]
    confidence = model.predict_proba(features)[0].max()
    return {
        "prediction": "high_risk" if prediction == 1 else "low_risk",
        "confidence": round(float(confidence), 2),
    }
