from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_predict_endpoint():
    payload = {
        "status": "A12",
        "duration": 12,
        "credit_history": "A34",
        "purpose": "A43",
        "credit_amount": 1500,
        "savings": "A61",
        "employment": "A73",
        "installment_rate": 2,
        "personal_status_sex": "A93",
        "other_debtors": "A101",
        "residence_since": 2,
        "property": "A121",
        "age": 35,
        "other_installment_plans": "A143",
        "housing": "A152",
        "existing_credits": 1,
        "job": "A173",
        "num_dependents": 1,
        "own_telephone": "A191",
        "foreign_worker": "A201"
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 200

    data = response.json()
    assert "risk_proba" in data
    assert "credit_score" in data
    assert 0 <= data["risk_proba"] <= 1
    assert 0 <= data["credit_score"] <= 100
