"""
Crime Rate & Safety Analysis — Flask REST API Backend
Deployed on Render | Serves predictions via JSON API
"""

import os
import warnings
import joblib
import numpy as np
import pandas as pd
from flask import Flask, jsonify, request
from flask_cors import CORS

# ─── App Setup ────────────────────────────────────────────────────────────────
app = Flask(__name__)
CORS(app, resources={r"/api/*": {"origins": "*"}})

# ─── Load Model ───────────────────────────────────────────────────────────────
MODEL_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "crime_resolution_model.pkl")

with warnings.catch_warnings():
    warnings.simplefilter("ignore")
    _data = joblib.load(MODEL_PATH)

model   = _data["model"]
COLUMNS = _data["columns"]   # 49 clean column names from the notebook

# ─── Feature Catalogue ────────────────────────────────────────────────────────
COUNTRIES = [
    "Brazil", "Canada", "Egypt", "France", "Germany", "India",
    "Indonesia", "Mexico", "Nigeria", "Pakistan", "South Africa",
    "Turkey", "UK", "USA",
]
CRIME_TYPES = [
    "Assault", "Burglary", "Cybercrime", "Domestic Violence",
    "Drug Offense", "Extortion", "Fraud", "Kidnapping", "Murder",
    "Robbery", "Sexual Assault", "Theft", "Trafficking", "Vandalism",
]
AREA_TYPES     = ["Rural", "Suburban", "Urban"]
WEAPONS        = ["Chemical", "Firearm", "Knife", "Unknown", "Vehicle"]
CCTV_OPTIONS   = ["Full Coverage", "No Coverage", "Partial Coverage"]
GANG_OPTIONS   = ["No", "Unknown", "Yes"]
LIGHTING       = ["Partially Lit", "Poorly Lit", "Well Lit"]
SUSPECT_STATUS = [
    "Acquitted", "Arrested", "At Large", "Convicted",
    "Under Investigation", "Unknown",
]

MODEL_METRICS = {
    "accuracy":     76.14,
    "precision":    63.66,
    "recall":       46.50,
    "f1_score":     53.74,
    "roc_auc":      80.10,
    "algorithm":    "Logistic Regression",
    "dataset_size": 7900,
    "test_size":    1580,
}


def build_feature_vector(data: dict) -> pd.DataFrame:
    """
    Convert raw JSON/form data into a 49-feature DataFrame that matches
    the column order the model was trained on (using COLUMNS from the pkl).
    """
    row = {col: 0.0 for col in COLUMNS}

    # Numeric
    row["crime_severity_score"] = float(data.get("crime_severity_score", 5.0))

    # Country one-hot
    country = data.get("country", "")
    if f"country_{country}" in row:
        row[f"country_{country}"] = 1.0

    # Area type one-hot
    area = data.get("area_type", "")
    if f"area_type_{area}" in row:
        row[f"area_type_{area}"] = 1.0

    # Crime type one-hot
    crime = data.get("crime_type", "")
    if f"crime_type_{crime}" in row:
        row[f"crime_type_{crime}"] = 1.0

    # Weapon used one-hot
    weapon = data.get("weapon_used", "")
    if f"weapon_used_{weapon}" in row:
        row[f"weapon_used_{weapon}"] = 1.0

    # CCTV coverage one-hot
    cctv = data.get("cctv_coverage", "")
    if f"cctv_coverage_{cctv}" in row:
        row[f"cctv_coverage_{cctv}"] = 1.0

    # Gang related one-hot
    gang = data.get("gang_related", "")
    if f"gang_related_{gang}" in row:
        row[f"gang_related_{gang}"] = 1.0

    # Lighting condition one-hot
    lighting = data.get("lighting_condition", "")
    if f"lighting_condition_{lighting}" in row:
        row[f"lighting_condition_{lighting}"] = 1.0

    # Suspect status one-hot
    suspect = data.get("suspect_status", "")
    if f"suspect_status_{suspect}" in row:
        row[f"suspect_status_{suspect}"] = 1.0

    return pd.DataFrame([row], columns=COLUMNS)


def get_risk_analysis(data: dict) -> dict:
    """Generate per-factor risk / positive insights."""
    risk     = []
    positive = []

    severity = float(data.get("crime_severity_score", 5.0))
    crime    = data.get("crime_type", "")
    weapon   = data.get("weapon_used", "")
    cctv     = data.get("cctv_coverage", "")
    suspect  = data.get("suspect_status", "")
    lighting = data.get("lighting_condition", "")
    gang     = data.get("gang_related", "")

    if severity >= 8:
        risk.append({"icon": "⚠️", "factor": "High Severity Crime",
                     "detail": f"Severity score {severity:.1f}/10 indicates a serious incident"})
    elif severity <= 3:
        positive.append({"icon": "✅", "factor": "Low Severity",
                         "detail": f"Lower severity ({severity:.1f}/10) improves resolution chances"})

    if weapon in ("Firearm", "Chemical"):
        risk.append({"icon": "🔫", "factor": "Dangerous Weapon",
                     "detail": f"{weapon} usage complicates the investigation"})
    elif weapon == "Unknown":
        risk.append({"icon": "❓", "factor": "Unknown Weapon",
                     "detail": "Unidentified weapon hinders evidence collection"})

    if cctv == "Full Coverage":
        positive.append({"icon": "📹", "factor": "Full CCTV Coverage",
                         "detail": "Complete surveillance aids the investigation"})
    elif cctv == "No Coverage":
        risk.append({"icon": "🚫", "factor": "No CCTV Coverage",
                     "detail": "Lack of surveillance significantly impacts evidence"})

    if suspect == "Arrested":
        positive.append({"icon": "🔒", "factor": "Suspect Arrested",
                         "detail": "Suspect in custody greatly improves resolution likelihood"})
    elif suspect == "Convicted":
        positive.append({"icon": "⚖️", "factor": "Suspect Convicted",
                         "detail": "Case already has judicial resolution"})
    elif suspect == "At Large":
        risk.append({"icon": "🏃", "factor": "Suspect At Large",
                     "detail": "Fugitive suspect reduces immediate resolution probability"})

    if lighting == "Well Lit":
        positive.append({"icon": "💡", "factor": "Well-Lit Environment",
                         "detail": "Good lighting improves witness accounts and evidence"})
    elif lighting == "Poorly Lit":
        risk.append({"icon": "🌑", "factor": "Poor Lighting",
                     "detail": "Low visibility impacts investigation quality"})

    if gang == "Yes":
        risk.append({"icon": "⚡", "factor": "Gang Related Activity",
                     "detail": "Gang involvement adds complexity to the investigation"})

    if crime in ("Theft", "Vandalism", "Burglary"):
        positive.append({"icon": "📋", "factor": f"{crime} — Higher Resolution Rate",
                         "detail": "This crime type statistically has better resolution outcomes"})
    elif crime in ("Murder", "Kidnapping", "Trafficking"):
        risk.append({"icon": "🔍", "factor": f"{crime} — Complex Investigation",
                     "detail": "This crime type typically requires extensive investigative resources"})

    return {"risk_factors": risk, "positive_factors": positive}


# ─── Routes ───────────────────────────────────────────────────────────────────

@app.route("/")
def health():
    return jsonify({"status": "ok", "service": "Crime Analysis API", "version": "1.0"})


@app.route("/api/health")
def api_health():
    return jsonify({
        "status": "ok",
        "model_loaded": True,
        "features": len(COLUMNS),
        "algorithm": "Logistic Regression",
    })


@app.route("/api/metadata")
def api_metadata():
    """Return all dropdown options and model metadata to the frontend."""
    return jsonify({
        "countries":        COUNTRIES,
        "crime_types":      CRIME_TYPES,
        "area_types":       AREA_TYPES,
        "weapons":          WEAPONS,
        "cctv_options":     CCTV_OPTIONS,
        "gang_options":     GANG_OPTIONS,
        "lighting_options": LIGHTING,
        "suspect_options":  SUSPECT_STATUS,
        "model_metrics":    MODEL_METRICS,
    })


@app.route("/api/predict", methods=["POST"])
def api_predict():
    """
    POST JSON with crime incident fields.
    Returns prediction, probabilities, and risk analysis.
    """
    try:
        data = request.get_json(force=True)
        if not data:
            return jsonify({"error": "No JSON body received"}), 400

        X = build_feature_vector(data)

        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            prediction = int(model.predict(X)[0])
            proba      = model.predict_proba(X)[0].tolist()

        resolved_prob   = round(proba[1] * 100, 2)
        unresolved_prob = round(proba[0] * 100, 2)
        confidence      = round(max(proba) * 100, 2)

        analysis = get_risk_analysis(data)

        return jsonify({
            "prediction":       prediction,
            "verdict":          "Resolved" if prediction == 1 else "Unresolved",
            "resolved":         prediction == 1,
            "resolved_prob":    resolved_prob,
            "unresolved_prob":  unresolved_prob,
            "confidence":       confidence,
            "risk_factors":     analysis["risk_factors"],
            "positive_factors": analysis["positive_factors"],
            "input_summary": {
                "crime_type":           data.get("crime_type", "N/A"),
                "country":              data.get("country", "N/A"),
                "area_type":            data.get("area_type", "N/A"),
                "crime_severity_score": float(data.get("crime_severity_score", 5.0)),
                "weapon_used":          data.get("weapon_used", "N/A"),
                "suspect_status":       data.get("suspect_status", "N/A"),
                "cctv_coverage":        data.get("cctv_coverage", "N/A"),
                "lighting_condition":   data.get("lighting_condition", "N/A"),
                "gang_related":         data.get("gang_related", "N/A"),
            },
        })

    except Exception as exc:
        return jsonify({"error": str(exc)}), 500


# ─── Entrypoint ───────────────────────────────────────────────────────────────
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
