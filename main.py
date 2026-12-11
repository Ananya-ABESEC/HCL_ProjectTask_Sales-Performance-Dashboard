from pathlib import Path
from src.data_cleaning import clean_sales_data
from src.sales_analysis import create_summary

BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "data" / "raw" / "sales_data.csv"
OUTPUT_DIR = BASE_DIR / "data" / "processed"

def main():
    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"Dataset not found: {INPUT_FILE}\n"
            "Place your retail CSV at data/raw/sales_data.csv."
        )

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    cleaned, quality = clean_sales_data(INPUT_FILE)
    cleaned_path = OUTPUT_DIR / "sales_cleaned.csv"
    quality_path = OUTPUT_DIR / "data_quality_summary.csv"
    cleaned.to_csv(cleaned_path, index=False)
    quality.to_csv(quality_path, index=False)

    summary = create_summary(cleaned, OUTPUT_DIR)
    print(f"Cleaned data saved to: {cleaned_path}")
    print(f"Quality summary saved to: {quality_path}")
    print(summary.to_string(index=False))

if __name__ == "__main__":
    main()
