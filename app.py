from fastapi import FastAPI
from pydantic import BaseModel
from predict import predict_disease

app = FastAPI(
    title="Disease Prediction API",
    description="Predict disease based on symptoms using ML ensemble",
    version="2.0"
)

# Request body schema
class SymptomsRequest(BaseModel):
    symptoms: str

@app.post("/predict")
def predict(request: SymptomsRequest):
    return predict_disease(request.symptoms)
