from fastapi import FastAPI, HTTPException

app = FastAPI()

# In-memory storage: everything is lost when the server restarts
data_store = []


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


@app.post("/data")
def submit_data(data: dict):
    data_store.append(data)
    return {"message": "Data received", "data": data}


@app.get("/data")
def get_all_data():
    return data_store


@app.get("/data/{index}")
def get_single_data(index: int):
    if index < 0 or index >= len(data_store):
        raise HTTPException(status_code=404, detail="Record not found")
    return data_store[index]
