from pydantic import BaseModel

class StudentInput(BaseModel):
    attendance: int
    study_hours: int
    previous_score: int

class PredictionResponse(BaseModel):
    prediction: int
