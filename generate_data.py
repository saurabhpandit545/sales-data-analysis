"""Generate a sample (synthetic) retail sales dataset.
Replace data/sales_data.csv with a real Kaggle dataset to analyze real data."""
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 2000

products = {
    "Laptop": ("Electronics", 55000, 0.18),
    "Smartphone": ("Electronics", 22000, 0.15),
    "Headphones": ("Electronics", 2500, 0.30),
    "Office Chair": ("Furniture", 7000, 0.22),
    "Study Desk": ("Furniture", 9000, 0.20),
    "Notebook Pack": ("Stationery", 300, 0.40),
    "Pen Set": ("Stationery", 150, 0.45),
    "Backpack": ("Accessories", 1800, 0.35),
}
regions = ["North", "South", "East", "West"]

names = rng.choice(list(products), n)
dates = pd.to_datetime("2024-01-01") + pd.to_timedelta(rng.integers(0, 365, n), unit="D")
qty = rng.integers(1, 6, n)
unit_price = np.array([products[p][1] for p in names]) * rng.uniform(0.9, 1.1, n)
margin = np.array([products[p][2] for p in names])

df = pd.DataFrame({
    "order_id": np.arange(1001, 1001 + n),
    "order_date": dates.strftime("%Y-%m-%d"),
    "region": rng.choice(regions, n, p=[0.25, 0.30, 0.20, 0.25]),
    "category": [products[p][0] for p in names],
    "product": names,
    "quantity": qty,
    "unit_price": unit_price.round(2),
})
df["profit"] = (df["quantity"] * df["unit_price"] * margin).round(2)

# add realistic mess to clean: duplicates and missing values
df.loc[rng.choice(n, 25, replace=False), "region"] = np.nan
df.loc[rng.choice(n, 15, replace=False), "quantity"] = np.nan
df = pd.concat([df, df.sample(20, random_state=1)], ignore_index=True)

df.to_csv("data/sales_data.csv", index=False)
print("Saved data/sales_data.csv with", len(df), "rows")
