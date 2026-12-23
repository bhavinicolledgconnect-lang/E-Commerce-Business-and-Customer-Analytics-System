
import pandas as pd
import os

DATA_PATH = "Dataset/Cleaned"

orders = pd.read_csv(f"{DATA_PATH}/olist_orders_dataset.csv")
items = pd.read_csv(f"{DATA_PATH}/olist_order_items_dataset.csv")
payments = pd.read_csv(f"{DATA_PATH}/olist_order_payments_dataset.csv")
customers = pd.read_csv(f"{DATA_PATH}/olist_customers_dataset.csv")
products = pd.read_csv(f"{DATA_PATH}/olist_products_dataset.csv")
translation = pd.read_csv(f"{DATA_PATH}/product_category_name_translation.csv")

# Convert date columns
orders["order_purchase_timestamp"] = pd.to_datetime(
    orders["order_purchase_timestamp"], errors="coerce"
)

# Merge datasets
sales = items.merge(orders, on="order_id", how="inner")
sales = sales.merge(products, on="product_id", how="left")
sales = sales.merge(translation, on="product_category_name", how="left")

# Basic Business KPIs
total_orders = orders["order_id"].nunique()
total_customers = customers["customer_unique_id"].nunique()
total_revenue = sales["price"].sum()
average_order_value = sales.groupby("order_id")["price"].sum().mean()

print("\n========== E-COMMERCE BUSINESS ANALYSIS ==========\n")

print("Total Orders:", total_orders)
print("Total Unique Customers:", total_customers)
print("Total Revenue: R$", round(total_revenue, 2))
print("Average Order Value: R$", round(average_order_value, 2))

# Top 10 Product Categories
category_column = "product_category_name_english"

top_categories = (
    sales.groupby(category_column)["price"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\n========== TOP 10 PRODUCT CATEGORIES ==========\n")
print(top_categories)

# Monthly Revenue
sales["month"] = sales["order_purchase_timestamp"].dt.to_period("M")

monthly_revenue = sales.groupby("month")["price"].sum()

print("\n========== MONTHLY REVENUE ==========\n")
print(monthly_revenue)

# Payment Method Analysis
payment_analysis = payments.groupby("payment_type")[
    "payment_value"
].sum().sort_values(ascending=False)

print("\n========== PAYMENT METHOD ANALYSIS ==========\n")
print(payment_analysis)

# Save analysis results
os.makedirs("Reports", exist_ok=True)

top_categories.to_csv("Reports/top_categories.csv")
monthly_revenue.to_csv("Reports/monthly_revenue.csv")
payment_analysis.to_csv("Reports/payment_analysis.csv")

print("\nEDA RESULTS SAVED SUCCESSFULLY!")
print("\n========== EDA COMPLETED ==========")
