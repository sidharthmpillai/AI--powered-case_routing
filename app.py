from flask import Flask, request, jsonify
import joblib
import pandas as pd

app = Flask(__name__)

# Load models and encoders
priority_model = joblib.load("models/priority_model.pkl")
sla_model = joblib.load("models/sla_model.pkl")
encoders = joblib.load("models/encoders.pkl")

le_priority = encoders["priority_encoder"]
le_impact = encoders["impact_encoder"]
le_dept = encoders["dept_encoder"]

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()

    description = data.get("description", "").lower()
    impact = data.get("impact", "Low")

    # Encode impact
    impact_enc = impact_encoder.transform([impact])[0]

    # Priority prediction
    text_vec = tfidf.transform([description])
    X_priority = hstack([text_vec, [[impact_enc]]])
    priority_pred = priority_model.predict(X_priority)[0]

    # SLA prediction
    desc_length = len(description)
    priority_enc = priority_encoder.transform([priority_pred])[0]

    X_sla = [[impact_enc, priority_enc, desc_length]]
    sla_pred = sla_model.predict(X_sla)[0]

    return jsonify({
        "predicted_priority": priority_pred,
        "sla_breach_risk": int(sla_pred)
    })

