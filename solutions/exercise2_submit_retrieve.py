# Exercise 2: Submit and retrieve data

from fastapi import FastAPI

app = FastAPI()

# In-memory storage
data_store = []

@app.post("/data")
def submit_data(data: dict):
    data_store.append(data)
    return {"message": "Data received", "data": data}

@app.get("/data")
def get_all_data():
    return data_store

@app.get("/data/{item_id}")
def get_single_data(item_id: int):
    if 0 <= item_id < len(data_store):
        return data_store[item_id]
    return {"error": "Item not found"}
