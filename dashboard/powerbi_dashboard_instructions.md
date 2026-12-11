# Power BI Dashboard Build Guide

## Data connection
Option A: Get Data > Text/CSV > `data/processed/sales_cleaned.csv`.
Option B: Get Data > Oracle Database > connect to the schema containing `SALES_FACT` or the reporting views.

Use the same cleaned dataset and filters as Python/SQL when reconciling totals.

## Suggested report layout
### Page 1 — Executive Overview
- KPI cards: Total Sales, Total Orders, Quantity Sold, Average Order Value
- Line chart: monthly sales
- Bar chart: sales by region
- Bar chart: top 10 products by sales
- Slicers: sale date, region, product category (if available)

### Page 2 — Product Performance
- Top products table
- Sales and quantity by product
- Category breakdown (if category exists)
- Drill-through to product details

### Page 3 — Regional Performance
- Sales by region
- Orders by region
- Monthly trend filtered by region

## DAX measures
```dax
Total Sales = SUM(sales_cleaned[sales_amount])

Total Orders = DISTINCTCOUNT(sales_cleaned[transaction_id])

Quantity Sold = SUM(sales_cleaned[quantity])

Average Order Value = DIVIDE([Total Sales], [Total Orders])

Product Count = DISTINCTCOUNT(sales_cleaned[product_id])
```

If your imported table is named differently, replace `sales_cleaned` in the measures with the actual table name.

## Acceptance checks
- Top 10 products match `sql/03_sales_analysis.sql`.
- Monthly sales match the SQL monthly aggregation.
- Total Sales differs from Python and Oracle by no more than 0.1%.
- Include at least 5 KPI/analysis measures and 3 slicers.
- Save the finished report as `dashboard/sales_performance_dashboard.pbix`.
