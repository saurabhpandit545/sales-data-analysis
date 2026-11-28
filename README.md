# Sales Data Analysis (Python, Pandas, SQL)

End-to-end analysis of a retail sales dataset: data cleaning, KPI calculation, SQL queries and visualization.

> **Note:** `data/sales_data.csv` is a sample dataset created by `generate_data.py` (2,020 rows with intentional duplicates and missing values). You can replace it with any real sales dataset (for example from Kaggle) and re-run `analysis.py`.

## What this project does
1. **Cleans data:** removes 20 duplicate rows, fills missing regions with "Unknown" and missing quantities with the median
2. **Calculates KPIs:** total revenue, total profit, profit margin, average order value
3. **Analyzes with Pandas:** monthly trend, category, region and top-product performance
4. **Answers business questions with SQL** (SQLite): revenue, profit and margin by category
5. **Visualizes results** with Matplotlib (charts saved in `/charts`)

## Key findings
- Total revenue is about 73.8M with a profit margin of 18.5%
- **Electronics** brings about 82% of revenue, but has the lowest margin (17.6%)
- **Stationery** has the highest margin (41.6%) but only a tiny share of revenue
- **South** is the top region by revenue; Laptops are the top product
- March 2024 was the strongest month and April 2024 the weakest

## Tech stack
Python, Pandas, NumPy, Matplotlib, SQL (SQLite)

## How to run
```bash
pip install -r requirements.txt
python generate_data.py
python analysis.py
```

## Project structure
```
sales-data-analysis/
├── data/sales_data.csv
├── charts/
├── generate_data.py
├── analysis.py
├── requirements.txt
└── README.md
```

## Author
Saurabh Tripathi | [LinkedIn](https://www.linkedin.com/in/saurabhtripathi45) | [GitHub](https://github.com/saurabhpandit545)
