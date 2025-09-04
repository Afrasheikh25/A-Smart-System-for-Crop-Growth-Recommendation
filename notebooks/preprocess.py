import os
import pandas as pd
import numpy as np
import pickle
from sklearn.preprocessing import StandardScaler

# --------------------------
# Paths
# --------------------------
DATA_DIR = os.path.join("data")
RAW_DATA_PATH = os.path.join(DATA_DIR, "raw.csv")
CLEAN_DATA_PATH = os.path.join(DATA_DIR, "clean_data.csv")
MODEL_PATH = os.path.join("models", "preprocess.pkl")

# --------------------------
# Load dataset
# --------------------------
print(f"Loading dataset from: {RAW_DATA_PATH}")
df = pd.read_csv(RAW_DATA_PATH)

print("\n--- Raw Data Info ---")
print(df.head())
print(df.info())

# --------------------------
# Basic Cleaning
# --------------------------

# Drop rows with missing values (if any)
df = df.dropna()

# Drop duplicates
df = df.drop_duplicates()

# Reset index
df = df.reset_index(drop=True)

# --------------------------
# Feature Scaling
# --------------------------
scaler = StandardScaler()

# Apply scaling only on numeric columns
numeric_cols = df.select_dtypes(include=[np.number]).columns
df[numeric_cols] = scaler.fit_transform(df[numeric_cols])

print("\n--- After Cleaning & Scaling ---")
print(df.head())

# --------------------------
# Save cleaned dataset
# --------------------------
df.to_csv(CLEAN_DATA_PATH, index=False)
print(f"\n✅ Cleaned dataset saved at: {CLEAN_DATA_PATH}")

# --------------------------
# Save preprocessing model
# --------------------------
os.makedirs("models", exist_ok=True)
with open(MODEL_PATH, "wb") as f:
    pickle.dump(scaler, f)

print(f"✅ Preprocessing model saved at: {MODEL_PATH}")
