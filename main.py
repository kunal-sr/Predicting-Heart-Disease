// ================= BACKEND (FastAPI) =================
// Put in backend/main.py

/*
from fastapi import FastAPI
from pydantic import BaseModel
import numpy as np
import joblib

app = FastAPI()

model = joblib.load("model.pkl")

class InputData(BaseModel):
    Age: float
    Cholesterol: float
    BloodPressure: float
    MaxHeartRate: float

@app.get("/")
def home():
    return {"status": "ok"}

@app.post("/predict")
def predict(data: InputData):
    try:
        input_array = np.array([[ 
            data.Age,
            data.Cholesterol,
            data.BloodPressure,
            data.MaxHeartRate
        ]])

        prediction = model.predict_proba(input_array)[0][1]

        return {
            "prediction": float(round(prediction, 3)),
            "status": "success"
        }
    except Exception as e:
        return {
            "message": str(e),
            "status": "error"
        }
*/


// ================= TEST CASES =================
// Valid Inputs
// 25, 150, 110, 170 → Low Risk
// 45, 220, 130, 150 → Medium Risk
// 65, 300, 160, 120 → High Risk

// Edge Cases
// API returns HTML instead of JSON → handled
// API returns error message → shown in UI
// prediction missing → handled
// backend crash → handled gracefully


// ================= DEPLOYMENT =================
// Backend → Render / Railway
// Frontend → Vercel

// Done 🚀
