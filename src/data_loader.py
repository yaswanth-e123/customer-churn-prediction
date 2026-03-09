import pandas as pd

def load_data(path):
    data = {
        "customers": pd.read_csv(f"{path}/olist_customers_dataset.csv"),
        "geolocation": pd.read_csv(f"{path}/olist_geolocation_dataset.csv"),
        "order_items": pd.read_csv(f"{path}/olist_order_items_dataset.csv"),
        "payments": pd.read_csv(f"{path}/olist_order_payments_dataset.csv"),
        "reviews": pd.read_csv(f"{path}/olist_order_reviews_dataset.csv"),
        "orders": pd.read_csv(f"{path}/olist_orders_dataset.csv"),
        "products": pd.read_csv(f"{path}/olist_products_dataset.csv"),
        "sellers": pd.read_csv(f"{path}/olist_sellers_dataset.csv"),
        "category": pd.read_csv(f"{path}/product_category_name_translation.csv")
    }
    
    return data