import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from fastapi.testclient import TestClient
from api.main import app

client = TestClient(app)


def test_health():
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json()["status"] == "ok"


def test_predict_valid():
    sample = {
        "Gender": "Female",
        "Customer Type": "Loyal Customer",
        "Age": 38,
        "Type of Travel": "Business travel",
        "Class": "Business",
        "Flight Distance": 1200,
        "Inflight wifi service": 2,
        "Departure/Arrival time convenient": 3,
        "Ease of Online booking": 2,
        "Gate location": 3,
        "Food and drink": 3,
        "Online boarding": 2,
        "Seat comfort": 4,
        "Inflight entertainment": 4,
        "On-board service": 4,
        "Leg room service": 4,
        "Baggage handling": 4,
        "Checkin service": 3,
        "Inflight service": 4,
        "Cleanliness": 4,
        "Departure Delay in Minutes": 18.0,
        "Arrival Delay in Minutes": 22.0,
    }
    res = client.post("/predict", json=sample)
    assert res.status_code == 200
    body = res.json()
    assert "dissatisfaction_risk" in body
    assert 0.0 <= body["dissatisfaction_risk"] <= 1.0


def test_predict_invalid_input():
    res = client.post("/predict", json={"Age": -5})
    assert res.status_code == 422
