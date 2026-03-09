import pickle
import pandas as pd
from pathlib import Path

MODEL_PATH = Path("model") / "churn_model.pkl"

with open(MODEL_PATH, "rb") as f:
    model_data = pickle.load(f)

model = model_data["model"]
scaler = model_data["scaler"]
threshold = model_data["threshold"]


def predict_churn(input_data: dict):
    df = pd.DataFrame([input_data])

    # feature engineering
    df["order_total_cost"] = df["price"] + df["freight_value"]
    df["high_shipping"] = (df["freight_value"] > 20).astype(int)
    df["shipping_ratio"] = df["freight_value"] / df["price"]
    df["shipping_expensive"] = (df["freight_value"] / df["price"] > 0.5).astype(int)
    df["many_installments"] = (df["payment_installments"] >= 3).astype(int)
    df["is_weekend"] = df["order_dayofweek"].isin([5, 6]).astype(int)

    # exact training order
    df = df[[
        "payment_installments",
        "price",
        "freight_value",
        "delivery_days",
        "approval_time_hours",
        "order_month",
        "order_dayofweek",
        "order_total_cost",
        "high_shipping",
        "shipping_ratio",
        "shipping_expensive",
        "many_installments",
        "is_weekend"
    ]]

    X_scaled = scaler.transform(df)

    X_scaled = pd.DataFrame(X_scaled, columns=df.columns)

    prob = model.predict_proba(X_scaled)[:,1][0]
    pred = int(prob > threshold)

    return {
        "churn_probability": float(prob),
        "prediction": pred
    }
