# src/app.py
from flask import Flask, request, jsonify
import pickle
import pandas as pd

# ========================
# Load trained pipeline
# ========================
with open("../models/pipeline.pkl", "rb") as f:
    pipeline = pickle.load(f)

app = Flask(__name__)

# ------------------------
# Health check endpoint
# ------------------------
@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "message": "API is running ✅"})

# ------------------------
# Prediction endpoint
# ------------------------
@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()
        df = pd.DataFrame([data])   # Convert input to DataFrame
        pred = pipeline.predict(df)[0]
        prob = pipeline.predict_proba(df)[0][1]

        return jsonify({
            "needs_irrigation": int(pred),
            "probability": round(float(prob), 3)
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 400

# ------------------------
# Run server
# ------------------------
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
