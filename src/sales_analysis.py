from pathlib import Path
import pandas as pd

def create_summary(df: pd.DataFrame, output_dir: Path) -> pd.DataFrame:
    total_sales = df["sales_amount"].sum()
    total_orders = df["transaction_id"].nunique()
    quantity_sold = df["quantity"].sum()
    aov = total_sales / total_orders if total_orders else 0

    kpis = pd.DataFrame([
        {"kpi": "Total Sales", "value": round(float(total_sales), 2)},
        {"kpi": "Total Orders", "value": int(total_orders)},
        {"kpi": "Quantity Sold", "value": round(float(quantity_sold), 2)},
        {"kpi": "Average Order Value", "value": round(float(aov), 2)},
    ])
    kpis.to_csv(output_dir / "kpi_summary.csv", index=False)

    monthly = (df.groupby("sale_month", as_index=False)["sales_amount"]
                 .sum().sort_values("sale_month"))
    monthly.to_csv(output_dir / "monthly_sales.csv", index=False)

    regional = (df.groupby("region", as_index=False)["sales_amount"]
                  .sum().sort_values("sales_amount", ascending=False))
    regional.to_csv(output_dir / "regional_sales.csv", index=False)

    products = (df.groupby(["product_id", "product_name"], as_index=False)["sales_amount"]
                  .sum().sort_values("sales_amount", ascending=False).head(10))
    products.to_csv(output_dir / "top_10_products.csv", index=False)
    return kpis
