"""Sales Data Analysis: cleaning, KPIs, SQL queries and charts."""
import sqlite3
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# 1. Load
df = pd.read_csv("data/sales_data.csv", parse_dates=["order_date"])
print("Raw rows:", len(df))

# 2. Clean
df = df.drop_duplicates()
df["region"] = df["region"].fillna("Unknown")
df["quantity"] = df["quantity"].fillna(df["quantity"].median())
df["revenue"] = df["quantity"] * df["unit_price"]
df["month"] = df["order_date"].dt.to_period("M").astype(str)
print("Clean rows:", len(df))

# 3. KPIs
total_rev = df["revenue"].sum()
total_profit = df["profit"].sum()
print(f"\nTotal revenue: {total_rev:,.0f}")
print(f"Total profit : {total_profit:,.0f}")
print(f"Profit margin: {total_profit / total_rev:.1%}")
print(f"Avg order value: {df['revenue'].mean():,.0f}")

# 4. Pandas analysis
monthly = df.groupby("month")["revenue"].sum()
by_category = df.groupby("category")[["revenue", "profit"]].sum().sort_values("revenue", ascending=False)
by_region = df.groupby("region")["revenue"].sum().sort_values(ascending=False)
top_products = df.groupby("product")["revenue"].sum().sort_values(ascending=False).head(5)
margin_cat = (by_category["profit"] / by_category["revenue"]).sort_values(ascending=False)

print("\nRevenue by category:\n", by_category.round(0))
print("\nRevenue by region:\n", by_region.round(0))
print("\nTop 5 products:\n", top_products.round(0))
print("\nProfit margin by category:\n", margin_cat.round(3))
print("\nBest month:", monthly.idxmax(), "| Weakest month:", monthly.idxmin())

# 5. SQL (SQLite) - same questions answered with SQL
conn = sqlite3.connect(":memory:")
df.assign(order_date=df["order_date"].astype(str)).to_sql("sales", conn, index=False)
query = """
SELECT category,
       ROUND(SUM(revenue), 0)            AS total_revenue,
       ROUND(SUM(profit), 0)             AS total_profit,
       ROUND(SUM(profit)/SUM(revenue)*100, 1) AS margin_pct
FROM sales
GROUP BY category
ORDER BY total_revenue DESC;
"""
print("\nSQL result:\n", pd.read_sql(query, conn))

# 6. Charts
plt.style.use("seaborn-v0_8-whitegrid")
monthly.plot(kind="line", marker="o", figsize=(9, 4), title="Monthly Revenue")
plt.ylabel("Revenue"); plt.tight_layout(); plt.savefig("charts/monthly_revenue.png", dpi=120); plt.close()

by_category["revenue"].plot(kind="bar", figsize=(7, 4), title="Revenue by Category")
plt.ylabel("Revenue"); plt.xticks(rotation=0); plt.tight_layout(); plt.savefig("charts/revenue_by_category.png", dpi=120); plt.close()

by_region.plot(kind="bar", figsize=(7, 4), title="Revenue by Region")
plt.ylabel("Revenue"); plt.xticks(rotation=0); plt.tight_layout(); plt.savefig("charts/revenue_by_region.png", dpi=120); plt.close()
print("\nCharts saved in charts/")
