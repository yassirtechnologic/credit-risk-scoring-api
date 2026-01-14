from fastapi import FastAPI
import joblib
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "models" / "credit_scoring_model.joblib"

model = joblib.load(MODEL_PATH)

app = FastAPI(title="Credit Risk Scoring API")

@app.get("/")
def health_check():
    return {"status": "ok"}

def decision(score: float):
    if score >= 80:
        return "APPROVE"
    elif score >= 60:
        return "REVIEW"
    else:
        return "REJECT"

@app.post("/predict")
def predict(data: dict):
    df = pd.DataFrame([data])
    risk_proba = model.predict_proba(df)[:, 1][0]
    credit_score = round((1 - risk_proba) * 100, 2)

    return {
        "risk_proba": round(risk_proba, 4),
        "credit_score": credit_score,
        "decision": decision(credit_score)
    }