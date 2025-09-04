# evaluate.py
import pandas as pd
import pickle

# Load dataset (with labels)
df = pd.read_csv("../data/clean_labeled.csv")
print("✅ Loaded dataset with shape:", df.shape)

# Separate features and target
X = df.drop("needs_irrigation", axis=1)
y = df["needs_irrigation"]

# Load trained pipeline
with open("../models/pipeline.pkl", "rb") as f:
    pipeline = pickle.load(f)

# Evaluate
accuracy = pipeline.score(X, y)
print("📊 Evaluation Accuracy:", accuracy)

# Test with a sample row
sample = X.iloc[[0]]
prediction = pipeline.predict(sample)[0]
print(f"🔮 Sample prediction for row 0: {prediction} (Actual: {y.iloc[0]})")
