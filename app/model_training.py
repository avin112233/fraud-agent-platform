import pandas as pd
import joblib
import os

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder


df = pd.read_csv("data/raw_transactions.csv")

# Convert target
df["target"] = df["status"].map({
    "LEGIT": 0,
    "FRAUD": 1
})

# Encode categorical columns
categorical_cols = [
    "merchant",
    "country",
    "city",
    "device",
    "device_id",
    "ip_country"
]

encoders = {}

for col in categorical_cols:
    encoder = LabelEncoder()
    df[col] = encoder.fit_transform(df[col])
    encoders[col] = encoder

# Features
features = [
    "amount",
    "merchant",
    "country",
    "city",
    "device",
    "device_id",
    "ip_country",
    "hour",
    "is_new_device",
    "past_24h_txn_count",
    "avg_customer_amount"
]

X = df[features]
y = df["target"]

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X, y)

os.makedirs("models", exist_ok=True)

joblib.dump(model, "models/fraud_model.pkl")
joblib.dump(encoders, "models/encoders.pkl")
joblib.dump(features, "models/features.pkl")

print("Model trained and saved successfully.")