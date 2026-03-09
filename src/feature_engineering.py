import pandas as pd

def feature_engineering(df):

    # convert dates
    df["order_purchase_timestamp"] = pd.to_datetime(df["order_purchase_timestamp"])
    df["order_delivered_customer_date"] = pd.to_datetime(df["order_delivered_customer_date"])
    df["order_approved_at"] = pd.to_datetime(df["order_approved_at"])

    # delivery time
    df["delivery_days"] = (
        df["order_delivered_customer_date"] - df["order_purchase_timestamp"]
    ).dt.days

    # approval time
    df["approval_time_hours"] = (
        df["order_approved_at"] - df["order_purchase_timestamp"]
    ).dt.total_seconds() / 3600

    # total order value
    df["total_order_value"] = df["price"] + df["freight_value"]

    # time features
    df["order_month"] = df["order_purchase_timestamp"].dt.month
    df["order_dayofweek"] = df["order_purchase_timestamp"].dt.dayofweek

    # churn label
    df["churn"] = df["review_score"].apply(lambda x: 1 if x <= 2 else 0)
    df = df.drop_duplicates()
    df["order_total_cost"] = df["price"] + df["freight_value"]



    df["high_shipping"] = (df["freight_value"] > 20).astype(int)


    

    df["shipping_ratio"] = df["freight_value"] / df["price"]

    df["shipping_expensive"] = (df["freight_value"] / df["price"] > 0.5).astype(int)

    

    df["many_installments"] = (df["payment_installments"] >= 3).astype(int)

    df["is_weekend"] = df["order_dayofweek"].isin([5,6]).astype(int)



    # drop unwanted columns
    drop_cols = [
        "order_id",
        "customer_id",
        "customer_unique_id",
        "customer_zip_code_prefix",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_estimated_delivery_date",
        "order_purchase_timestamp",
        "order_delivered_customer_date",
        "customer_city",
        "total_order_value",
        "review_score",
        "total_items",
        "payment_value",
        "order_status",
        "customer_state"
    ]

    df = df.drop(columns=drop_cols)
    

    df = df.fillna({"delivery_days": df["delivery_days"].median(),"approval_time_hours": df["approval_time_hours"].median()})

    return df


if __name__ == "__main__":

    df = pd.read_csv(r'C:\Users\yashu\OneDrive\Desktop\cutomer_churn\data\cleaned_dataset\cleaned_datasets.csv')

    df = feature_engineering(df)

    df.to_csv(r'C:\Users\yashu\OneDrive\Desktop\cutomer_churn\data\cleaned_dataset\final_cleaned.csv', index=False)

    print("Feature engineering completed!")