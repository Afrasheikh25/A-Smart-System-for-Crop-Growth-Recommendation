import joblib
import pandas as pd

def load_preprocessor():
    return joblib.load("models/preprocess.pkl")

def load_data():
    return pd.read_csv("data/clean_data.csv")
# Simple crop coefficient (Kc) table
Kc = {
    ("wheat", "seedling"): 0.4, ("wheat", "vegetative"): 0.9,
    ("wheat", "flowering"): 1.1, ("wheat", "maturity"): 0.7,
    ("rice", "seedling"): 1.05, ("rice", "vegetative"): 1.2,
    ("rice", "flowering"): 1.25, ("rice", "maturity"): 0.9,
    ("maize", "seedling"): 0.5, ("maize", "vegetative"): 1.05,
    ("maize", "flowering"): 1.2, ("maize", "maturity"): 0.8
}

FIELD_CAPACITY = 45.0   # % soil moisture
REPLENISH_TO = 35.0     # target after irrigation

def etc_mm(tmean_c, crop_type, growth_stage):
    kc = Kc.get((crop_type, growth_stage), 1.0)
    # Simplified ET0 approx (based only on temperature)
    eto = max(0.0, 0.15 * (tmean_c - 5))
    return eto * kc

def suggest_irrigation_mm(soil_moisture_pct, etc_val):
    if soil_moisture_pct >= REPLENISH_TO:
        return 0.0
    deficit = REPLENISH_TO - soil_moisture_pct
    return round(deficit + etc_val, 1)
