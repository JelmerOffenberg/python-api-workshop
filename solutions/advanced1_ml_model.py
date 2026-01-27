# Advanced Exercise 1: Real Machine Learning Model

from fastapi import FastAPI
from pydantic import BaseModel
import pickle
from datetime import datetime

app = FastAPI()

# Load the trained model
with open('model.pkl', 'rb') as f:
    model_data = pickle.load(f)
    model = model_data['model']
    location_mapping = model_data['location_mapping']

class PredictInput(BaseModel):
    location: str
    value: float

@app.post("/predict")
def predict(data: PredictInput):
    # Encode location
    location_encoded = location_mapping.get(data.location, 0)

    # Create feature array
    features = [[location_encoded, data.value]]

    # Get prediction
    prediction = model.predict(features)[0]
    probability = model.predict_proba(features)[0]

    risk_level = "high_risk" if prediction == 1 else "low_risk"
    confidence = float(max(probability))

    return {
        "prediction": risk_level,
        "confidence": confidence
    }
