import pandas as pd
import numpy as np

# Load clean data
df = pd.read_csv("../data/clean_data.csv")
print("✅ Loaded clean_data.csv with shape:", df.shape)

# --- Create a target column ---
# Example: irrigation needed if average of sensors < threshold
df["needs_irrigation"] = (df[[col for col in df.columns if "sensor" in col]].mean(axis=1) < 0.5).astype(int)

# Save new dataset
df.to_csv("../data/clean_labeled.csv", index=False)
print("✅ Saved labeled dataset with 'needs_irrigation' column -> ../data/clean_labeled.csv")
print("🔎 New columns:", df.columns.tolist())
