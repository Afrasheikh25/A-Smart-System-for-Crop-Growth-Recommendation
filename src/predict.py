# src/predict.py
import pandas as pd
import pickle

# Load pipeline
with open("../models/pipeline.pkl", "rb") as f:
    pipeline = pickle.load(f)

# Example new soil sensor data (replace with real input later)
sample = pd.DataFrame([{
    "sensor_0": 12, "sensor_1": 8, "sensor_2": 15, "sensor_3": 20,
    "sensor_4": 30, "sensor_5": 14, "sensor_6": 18, "sensor_7": 25,
    "sensor_8": 22, "sensor_9": 19, "sensor_10": 28, "sensor_11": 10,
    "sensor_12": 17, "sensor_13": 23, "sensor_14": 11, "sensor_15": 21,
    "sensor_16": 16, "sensor_17": 12, "sensor_18": 27, "sensor_19": 24,
    "parcel_0": 1, "parcel_1": 0, "parcel_2": 1
}])

# Predict
pred = pipeline.predict(sample)[0]
print("💧 Needs Irrigation?" , "Yes" if pred == 1 else "No")
