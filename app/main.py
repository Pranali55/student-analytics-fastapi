from fastapi import FastAPI
from app.schemas import StudentInput, PredictionResponse
from app.database import save_prediction

import pickle

app = FastAPI(title="Student Analytics API")

with open("model.pkl", "rb") as f:
    model = pickle.load(f)

@app.post("/predict", response_model=PredictionResponse)
def predict(data: StudentInput):
    features = [[data.attendance, data.study_hours, data.previous_score]]
    result = int(model.predict(features)[0])
    save_prediction(data, result)
    return {"prediction": result}
