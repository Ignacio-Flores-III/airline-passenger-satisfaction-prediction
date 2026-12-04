from fastapi import FastAPI, HTTPException
import joblib
import pandas as pd

app = FastAPI(
    title="Airline Passenger Satisfaction & Risk API",
    description="Predicts passenger dissatisfaction risk from operational and digital journey touchpoints.",
    version="1.0.0",
)

model = joblib.load("artifacts/model.joblib")
REQUIRED_COLS = list(model.feature_names_in_)
RATING_COLS = [
    "Inflight wifi service",
    "Departure/Arrival time convenient",
    "Ease of Online booking",
    "Gate location",
    "Food and drink",
    "Online boarding",
    "Seat comfort",
    "Inflight entertainment",
    "On-board service",
    "Leg room service",
    "Baggage handling",
    "Checkin service",
    "Inflight service",
    "Cleanliness",
]


@app.get("/health")
def health():
    return {"status": "ok", "artifact": "artifacts/model.joblib", "features": len(REQUIRED_COLS)}


@app.post("/predict")
def predict(payload: dict):
    missing = [col for col in REQUIRED_COLS if col not in payload]
    if missing:
        raise HTTPException(status_code=422, detail=f"Missing required fields: {missing}")

    if not isinstance(payload.get("Age"), (int, float)) or not (7 <= payload["Age"] <= 100):
        raise HTTPException(status_code=422, detail="Age must be between 7 and 100.")

    for col in RATING_COLS:
        val = payload.get(col)
        if not isinstance(val, (int, float)) or not (0 <= val <= 5):
            raise HTTPException(status_code=422, detail=f"{col} must be an integer between 0 and 5.")

    row = pd.DataFrame([{col: payload[col] for col in REQUIRED_COLS}])
    probs = model.predict_proba(row)[0]
    classes = list(model.classes_)
    dissat_idx = classes.index("neutral or dissatisfied") if "neutral or dissatisfied" in classes else 0
    dissat_prob = float(probs[dissat_idx])
    pred_label = str(model.predict(row)[0])

    return {
        "predicted_satisfaction": pred_label,
        "dissatisfaction_risk": round(dissat_prob, 4),
        "recommended_action": "Trigger automated recovery voucher" if dissat_prob >= 0.82 else "Standard post-flight follow-up",
    }
