# Exercise 1: Basic API with Hello World

from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def hello_world():
    return {"message": "Hello world!"}

@app.get("/info")
def info():
    return {
        "name": "Data Analytics API",
        "version": "1.0",
        "description": "A simple API for data submission and retrieval"
    }
