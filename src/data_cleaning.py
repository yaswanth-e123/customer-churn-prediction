import pandas as pd
import numpy as np

def clean_orders(df):

    # Convert datetime columns
    date_cols = [
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date"
    ]

    for col in date_cols:
        df[col] = pd.to_datetime(df[col], errors="coerce")
    df["customer_zip_code_prefix"] = df["customer_zip_code_prefix"].astype(str)

    df["payment_installments"] = df["payment_installments"].astype("Int64")

    df["review_score"] = df["review_score"].astype("Int64")

    df["total_items"] = df["total_items"].astype("Int64")
    
    df["order_approved_at"] = df["order_approved_at"].fillna(df["order_purchase_timestamp"])
    
    df["payment_value"] = df["payment_value"].fillna(df["payment_value"].median())
    df["payment_installments"] = df["payment_installments"].fillna(df["payment_installments"].median())

    df["price"] = df["price"].fillna(df["price"].median())
    df["freight_value"] = df["freight_value"].fillna(df["freight_value"].median())
    df["total_items"] = df["total_items"].fillna(df["total_items"].median())

    df["review_score"] = df["review_score"].fillna(df["review_score"].median())
    return df


def remove_outliers(df):

    cols = ["payment_value","price","freight_value","total_items"]

    for col in cols:

        Q1 = df[col].quantile(0.25)
        Q3 = df[col].quantile(0.75)

        IQR = Q3 - Q1

        lower = Q1 - 1.5 * IQR
        upper = Q3 + 1.5 * IQR

        df = df[(df[col] >= lower) & (df[col] <= upper)]

    return df


def save_clean_data(df, path):

    df.to_csv(path, index=False)