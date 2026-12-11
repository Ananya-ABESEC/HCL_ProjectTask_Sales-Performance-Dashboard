import pandas as pd
from src.data_cleaning import clean_sales_data

def test_clean_sales_data_removes_duplicates_and_calculates_sales(tmp_path):
    source = pd.DataFrame([
        ["T1", "2025-01-01", "P1", "Widget", 2, 10, "North"],
        ["T1", "2025-01-01", "P1", "Widget", 2, 10, "North"],
        ["T2", "2025-01-02", "P2", "Gadget", 1, 5, "South"],
        ["T3", "bad-date", "P3", "Thing", 1, 8, "West"],
    ], columns=[
        "transaction_id", "sale_date", "product_id", "product_name",
        "quantity", "unit_price", "region"
    ])
    path = tmp_path / "sales.csv"
    source.to_csv(path, index=False)

    cleaned, quality = clean_sales_data(path)

    assert len(cleaned) == 2
    assert cleaned["sales_amount"].sum() == 25
    metrics = dict(zip(quality["metric"], quality["value"]))
    assert metrics["exact_duplicates_removed"] == 1
    assert metrics["rows_flagged_or_rejected"] == 1
