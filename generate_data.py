"""
Generates a star-schema dataset for an e-commerce fulfillment & inventory
analytics project — designed to mirror how data would actually land in
Snowflake via Fivetran, then get modeled for Power BI (fact + dimension
tables, not one flat file). This is the structure that differentiates a
pipeline-aware BI consultant from a dashboard-only one.
"""
import numpy as np
import pandas as pd
from datetime import date, timedelta

rng = np.random.default_rng(7)
OUT = "/home/claude/project-powerbi-fulfillment/data"

# ---------------- dim_date ----------------
start = date(2023, 1, 1)
end = date(2025, 12, 31)
dates = pd.date_range(start, end, freq="D")
dim_date = pd.DataFrame({
    "date_key": dates.strftime("%Y%m%d").astype(int),
    "date": dates.date.astype(str),
    "year": dates.year,
    "quarter": dates.quarter,
    "month": dates.month,
    "month_name": dates.strftime("%B"),
    "week": dates.isocalendar().week.astype(int),
    "day_of_week": dates.strftime("%A"),
})
dim_date.to_csv(f"{OUT}/dim_date.csv", index=False)

# ---------------- dim_warehouse ----------------
warehouses = [
    ("WH-01", "Newark Distribution Center", "North America", "United States", 50000),
    ("WH-02", "Dallas Fulfillment Hub", "North America", "United States", 65000),
    ("WH-03", "Manchester Depot", "Europe", "United Kingdom", 30000),
    ("WH-04", "Rotterdam Logistics Center", "Europe", "Netherlands", 42000),
    ("WH-05", "Singapore Regional Hub", "APAC", "Singapore", 28000),
]
dim_warehouse = pd.DataFrame(warehouses, columns=[
    "warehouse_key", "warehouse_name", "region", "country", "capacity_units"
])
dim_warehouse.to_csv(f"{OUT}/dim_warehouse.csv", index=False)

# ---------------- dim_product ----------------
product_lines = {
    "Outdoor Gear": ["Tents", "Backpacks", "Footwear", "Cookware"],
    "Home Fitness": ["Cardio Equipment", "Strength Equipment", "Yoga & Recovery"],
    "Smart Devices": ["Wearables", "Smart Home", "Audio"],
}
products = []
pk = 1000
for line, subs in product_lines.items():
    for sub in subs:
        for n in range(1, 9):
            unit_cost = round(float(rng.uniform(8, 180)), 2)
            unit_price = round(unit_cost * float(rng.uniform(1.4, 2.6)), 2)
            products.append({
                "product_key": pk,
                "product_name": f"{sub} Item {n}",
                "product_line": line,
                "product_subcategory": sub,
                "unit_cost": unit_cost,
                "unit_price": unit_price,
            })
            pk += 1
dim_product = pd.DataFrame(products)
dim_product.to_csv(f"{OUT}/dim_product.csv", index=False)

# ---------------- dim_customer ----------------
segments = ["Direct-to-Consumer", "Retail Partner", "Marketplace"]
regions = ["North America", "Europe", "APAC"]
customers = []
for ck in range(1, 401):
    customers.append({
        "customer_key": ck,
        "customer_segment": rng.choice(segments, p=[0.55, 0.3, 0.15]),
        "region": rng.choice(regions, p=[0.5, 0.3, 0.2]),
    })
dim_customer = pd.DataFrame(customers)
dim_customer.to_csv(f"{OUT}/dim_customer.csv", index=False)

# ---------------- fact_orders ----------------
N = 8000
date_keys = dim_date["date_key"].values
product_keys = dim_product["product_key"].values
warehouse_keys = dim_warehouse["warehouse_key"].values
customer_keys = dim_customer["customer_key"].values

rows = []
for i in range(N):
    date_key = int(rng.choice(date_keys))
    product_key = int(rng.choice(product_keys))
    warehouse_key = str(rng.choice(warehouse_keys))
    customer_key = int(rng.choice(customer_keys))

    unit_price = float(dim_product.loc[dim_product.product_key == product_key, "unit_price"].iloc[0])
    unit_cost = float(dim_product.loc[dim_product.product_key == product_key, "unit_cost"].iloc[0])

    qty_ordered = int(rng.integers(1, 20))
    # occasional partial fulfillment — the realistic fulfillment-analytics angle
    fulfillment_rate = rng.choice([1.0, 1.0, 1.0, 0.9, 0.75, 0.5], p=[0.7, 0.1, 0.05, 0.08, 0.05, 0.02])
    qty_shipped = int(round(qty_ordered * fulfillment_rate))

    order_to_ship_days = int(rng.integers(0, 7)) if fulfillment_rate == 1.0 else int(rng.integers(3, 14))

    revenue = round(qty_shipped * unit_price, 2)
    fulfillment_cost = round(qty_shipped * (unit_cost * 0.15 + rng.uniform(0.5, 4)), 2)

    rows.append({
        "order_id": f"ORD-{100000 + i}",
        "date_key": date_key,
        "warehouse_key": warehouse_key,
        "product_key": product_key,
        "customer_key": customer_key,
        "quantity_ordered": qty_ordered,
        "quantity_shipped": qty_shipped,
        "order_to_ship_days": order_to_ship_days,
        "revenue": revenue,
        "fulfillment_cost": fulfillment_cost,
    })

fact_orders = pd.DataFrame(rows)
fact_orders.to_csv(f"{OUT}/fact_orders.csv", index=False)

print("dim_date:", dim_date.shape)
print("dim_warehouse:", dim_warehouse.shape)
print("dim_product:", dim_product.shape)
print("dim_customer:", dim_customer.shape)
print("fact_orders:", fact_orders.shape)
print("\nTotal revenue: $%.0f" % fact_orders["revenue"].sum())
print("Avg fulfillment rate: %.1f%%" % ((fact_orders.quantity_shipped.sum() / fact_orders.quantity_ordered.sum()) * 100))
