
import pandas as pd
import os

DATA_PATH = "Dataset"
OUTPUT_PATH = "Dataset/Cleaned"

os.makedirs(OUTPUT_PATH, exist_ok=True)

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

print("\n========== DATA CLEANING STARTED ==========\n")

for file in files:

    input_file = os.path.join(DATA_PATH, file)

    df = pd.read_csv(input_file)

    original_rows = len(df)

    df = df.drop_duplicates()

    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].str.strip()

    output_file = os.path.join(OUTPUT_PATH, file)

    df.to_csv(output_file, index=False)

    print("File:", file)
    print("Original Rows:", original_rows)
    print("Cleaned Rows:", len(df))
    print("Duplicates Removed:", original_rows - len(df))
    print("-----------------------------------")

print("\n========== DATA CLEANING COMPLETED ==========")
