
import pandas as pd
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import os

print("VISUALIZATION SCRIPT STARTED...")

# ==========================================
# CONFIGURATION
# ==========================================

DATA_PATH = "Dataset/Cleaned"
OUTPUT_PATH = "Visualizations"

os.makedirs(OUTPUT_PATH, exist_ok=True)

# ==========================================
# LOAD DATASETS
# ==========================================

print("Loading datasets...")

orders = pd.read_csv(f"{DATA_PATH}/olist_orders_dataset.csv")
items = pd.read_csv(f"{DATA_PATH}/olist_order_items_dataset.csv")
products = pd.read_csv(f"{DATA_PATH}/olist_products_dataset.csv")
payments = pd.read_csv(f"{DATA_PATH}/olist_order_payments_dataset.csv")
customers = pd.read_csv(f"{DATA_PATH}/olist_customers_dataset.csv")
translation = pd.read_csv(
    f"{DATA_PATH}/product_category_name_translation.csv"
)

# ==========================================
# DATA PREPARATION
# ==========================================

orders["order_purchase_timestamp"] = pd.to_datetime(
    orders["order_purchase_timestamp"], errors="coerce"
)

sales = items.merge(orders, on="order_id", how="inner")
sales = sales.merge(products, on="product_id", how="left")
sales = sales.merge(translation, on="product_category_name", how="left")

print("Datasets loaded successfully!")

# ==========================================
# 1. MONTHLY REVENUE TREND
# ==========================================

print("Creating monthly revenue chart...")

sales["month"] = sales["order_purchase_timestamp"].dt.to_period("M")

monthly_revenue = (
    sales.groupby("month")["price"]
    .sum()
    .reset_index()
)

plt.figure(figsize=(14, 6))
plt.plot(
    monthly_revenue["month"].astype(str),
    monthly_revenue["price"],
    marker="o"
)
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue (R$)")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.savefig(f"{OUTPUT_PATH}/monthly_revenue.png", dpi=300)
plt.close()

# ==========================================
# 2. TOP 10 PRODUCT CATEGORIES
# ==========================================

print("Creating category chart...")

category_column = "product_category_name_english"

top_categories = (
    sales.dropna(subset=[category_column])
    .groupby(category_column)["price"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .sort_values()
)

plt.figure(figsize=(12, 7))
plt.barh(top_categories.index, top_categories.values)
plt.title("Top 10 Product Categories by Revenue")
plt.xlabel("Revenue (R$)")
plt.ylabel("Product Category")
plt.tight_layout()
plt.savefig(f"{OUTPUT_PATH}/top_10_categories.png", dpi=300)
plt.close()

# ==========================================
# 3. PAYMENT METHOD ANALYSIS
# ==========================================

print("Creating payment chart...")

payment_analysis = (
    payments.groupby("payment_type")["payment_value"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(9, 6))
plt.bar(payment_analysis.index, payment_analysis.values)
plt.title("Revenue by Payment Method")
plt.xlabel("Payment Method")
plt.ylabel("Payment Value (R$)")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(f"{OUTPUT_PATH}/payment_method_analysis.png", dpi=300)
plt.close()

# ==========================================
# 4. ORDER STATUS ANALYSIS
# ==========================================

print("Creating order status chart...")

order_status = orders["order_status"].value_counts()

plt.figure(figsize=(10, 6))
plt.bar(order_status.index, order_status.values)
plt.title("Order Status Distribution")
plt.xlabel("Order Status")
plt.ylabel("Number of Orders")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(f"{OUTPUT_PATH}/order_status.png", dpi=300)
plt.close()

# ==========================================
# 5. TOP 10 CUSTOMER STATES
# ==========================================

print("Creating customer state chart...")

state_customers = (
    customers.groupby("customer_state")["customer_unique_id"]
    .nunique()
    .sort_values(ascending=False)
    .head(10)
    .sort_values()
)

plt.figure(figsize=(10, 6))
plt.barh(state_customers.index, state_customers.values)
plt.title("Top 10 States by Unique Customers")
plt.xlabel("Unique Customers")
plt.ylabel("State")
plt.tight_layout()
plt.savefig(f"{OUTPUT_PATH}/top_customer_states.png", dpi=300)
plt.close()

# ==========================================
# COMPLETION
# ==========================================

print("\n======================================")
print("ALL VISUALIZATIONS CREATED SUCCESSFULLY")
print("======================================")
print("Saved charts in:", OUTPUT_PATH)
print("1. monthly_revenue.png")
print("2. top_10_categories.png")
print("3. payment_method_analysis.png")
print("4. order_status.png")
print("5. top_customer_states.png")
print("\nVISUALIZATION COMPLETED!")
