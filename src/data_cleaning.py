from pathlib import Path
import pandas as pd

REQUIRED_COLUMNS = [
    "transaction_id", "sale_date", "product_id", "product_name",
    "quantity", "unit_price", "region"
]

def clean_sales_data(file_path):
    df = pd.read_csv(file_path)
    df.columns = [str(c).strip().lower().replace(" ", "_") for c in df.columns]

    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing:
        raise ValueError(
            "CSV is missing required canonical columns: "
            + ", ".join(missing)
            + ". Rename your source columns or map them before running."
        )

    rows_read = len(df)
    df = df.drop_duplicates().copy()
    exact_duplicates_removed = rows_read - len(df)

    for col in ["transaction_id", "product_id", "product_name", "region"]:
        df[col] = df[col].astype("string").str.strip()

    df["sale_date"] = pd.to_datetime(df["sale_date"], errors="coerce")
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
    df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce")

    missing_required = df[REQUIRED_COLUMNS].isna().any(axis=1)
    invalid_quantity = df["quantity"].le(0)
    invalid_price = df["unit_price"].lt(0)
    invalid_date = df["sale_date"].isna()

    invalid_mask = missing_required | invalid_quantity | invalid_price | invalid_date
    rejected = int(invalid_mask.sum())
    valid = df.loc[~invalid_mask].copy()
    valid["sales_amount"] = valid["quantity"] * valid["unit_price"]
    valid["sale_month"] = valid["sale_date"].dt.to_period("M").astype(str)

    quality = pd.DataFrame([
        {"metric": "rows_read", "value": rows_read},
        {"metric": "exact_duplicates_removed", "value": exact_duplicates_removed},
        {"metric": "rows_flagged_or_rejected", "value": rejected},
        {"metric": "valid_rows_output", "value": len(valid)},
        {"metric": "total_sales_valid_rows", "value": round(valid["sales_amount"].sum(), 2)},
    ])
    return valid, quality
