import pandas as pd
import os

DATA_PATH = "Dataset"

datasets = {
    "Customers": "olist_customers_dataset.csv",
    "Geolocation": "olist_geolocation_dataset.csv",
    "Orders": "olist_orders_dataset.csv",
    "Order Items": "olist_order_items_dataset.csv",
    "Payments": "olist_order_payments_dataset.csv",
    "Reviews": "olist_order_reviews_dataset.csv",
    "Products": "olist_products_dataset.csv",
    "Sellers": "olist_sellers_dataset.csv",
    "Category Translation": "product_category_name_translation.csv"
}

print("\n========== E-COMMERCE DATASET SUMMARY ==========\n")

for name, file in datasets.items():
    path = os.path.join(DATA_PATH, file)
    df = pd.read_csv(path)

    print(f"{name}: {df.shape[0]:,} Rows | {df.shape[1]} Columns")

print("\n========== ALL DATASETS LOADED SUCCESSFULLY ==========")