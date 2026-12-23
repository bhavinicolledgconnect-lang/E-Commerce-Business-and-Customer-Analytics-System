import pandas as pd
import os

DATA_PATH = "Dataset"

files = [
    "olist_customers_dataset.csv",
    "olist_geolocation_dataset.csv",
    "olist_orders_dataset.csv",
    "olist_order_items_dataset.csv",
    "olist_order_payments_dataset.csv",
    "olist_order_reviews_dataset.csv",
    "olist_products_dataset.csv",
    "olist_sellers_dataset.csv",
    "product_category_name_translation.csv"
]

print("\n========== DATA QUALITY REPORT ==========\n")

for file in files:

    df = pd.read_csv(os.path.join(DATA_PATH, file))

    print("\nDataset:", file)
    print("Rows:", df.shape[0])
    print("Columns:", df.shape[1])
    print("Missing Values:", df.isnull().sum().sum())
    print("Duplicate Rows:", df.duplicated().sum())

print("\n========== QUALITY CHECK COMPLETED ==========")