from fastapi import FastAPI
from pydantic import BaseModel
import joblib

app = FastAPI()

# Load the trained model
model = joblib.load("budget_model.pkl")  # Make sure this file exists in backend folder

# Define request schema
class FamilyData(BaseModel):
    income: float
    rent: float
    groceries: float
    transport: float
    education: float
    entertainment: float

@app.post("/predict")
def predict_savings(data: FamilyData):
    features = [[
        data.income,
        data.rent,
        data.groceries,
        data.transport,
        data.education,
        data.entertainment
    ]]
    predicted = model.predict(features)[0]
    return {"predicted_savings": round(predicted, 2)}
