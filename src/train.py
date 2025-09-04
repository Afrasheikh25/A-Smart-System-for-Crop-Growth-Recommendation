# train.py
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
import pickle
import os

# --- Load labeled dataset ---
df = pd.read_csv("../data/clean_labeled.csv")
print("✅ Data loaded with shape:", df.shape)

# Features & target
X = df.drop("needs_irrigation", axis=1)
y = df["needs_irrigation"]

# Assume all are numeric for now
num_features = X.columns.tolist()

# Preprocessing
preprocess = ColumnTransformer([
    ("num", StandardScaler(), num_features)
])

# Model
model = LogisticRegression(max_iter=500)

pipeline = Pipeline([
    ("preprocess", preprocess),
    ("classifier", model)
])

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
pipeline.fit(X_train, y_train)

print("✅ Train Accuracy:", pipeline.score(X_train, y_train))
print("✅ Test Accuracy:", pipeline.score(X_test, y_test))

# Save models
os.makedirs("../models", exist_ok=True)
with open("../models/pipeline.pkl", "wb") as f:
    pickle.dump(pipeline, f)

print("✅ Full pipeline saved to ../models/pipeline.pkl")
