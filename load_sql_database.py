
import pandas as pd
import sqlite3
import os

# ==========================================
# E-COMMERCE SQL DATABASE CREATION
# ==========================================

DATA_PATH = "Dataset/Cleaned"
DB_PATH = "ecommerce.db"

print("Starting SQL Database Creation...")

# Connect to SQLite database
connection = sqlite3.connect(DB_PATH)

# CSV files and SQL table names
datasets = {
    "olist_customers_dataset.csv": "customers",
    "olist_orders_dataset.csv": "orders",
    "olist_order_items_dataset.csv": "order_items",
    "olist_order_payments_dataset.csv": "payments",
    "olist_order_reviews_dataset.csv": "reviews",
    "olist_products_dataset.csv": "products",
    "olist_sellers_dataset.csv": "sellers",
    "olist_geolocation_dataset.csv": "geolocation",
    "product_category_name_translation.csv": "category_translation"
}

# Import CSV files into SQLite
for filename, table_name in datasets.items():

    file_path = os.path.join(DATA_PATH, filename)

    print(f"Importing {filename}...")

    df = pd.read_csv(file_path)

    df.to_sql(
        table_name,
        connection,
        if_exists="replace",
        index=False
    )

    print(
        f"{table_name} table created successfully "
        f"| Rows: {len(df)}"
    )

# Verify tables
cursor = connection.cursor()

cursor.execute(
    "SELECT name FROM sqlite_master WHERE type='table' ORDER BY name"
)

tables = cursor.fetchall()

print("\n========== DATABASE TABLES ==========")

for table in tables:
    print(table[0])

connection.close()

print("\n======================================")
print("SQL DATABASE CREATED SUCCESSFULLY!")
print("Database:", DB_PATH)
print("======================================")
