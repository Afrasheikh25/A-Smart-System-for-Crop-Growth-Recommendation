import pandas as pd

# Load cleaned data
clean_data = pd.read_csv("../data/clean_data.csv")

print("📊 Dataset Information:")
print(clean_data.info())
print("\n🔍 First 5 rows:")
print(clean_data.head())

# Check missing values
if clean_data.isnull().sum().any():
    print("⚠️ Warning: Dataset still has missing values.")
else:
    print("✅ Step 2 Complete: No missing values found.")
