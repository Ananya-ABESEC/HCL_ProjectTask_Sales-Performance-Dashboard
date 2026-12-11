# Sales Performance Dashboard

An end-to-end retail sales analytics project using **Python, Pandas, Oracle SQL, and Power BI**.

## 1. Objective
Clean retail transaction data, load it into Oracle, calculate business KPIs, and build an interactive Power BI dashboard to understand revenue, order volume, product performance, monthly trends, and regional performance.

## 2. Repository structure
```text
data/raw/                 Original CSV (not committed if large/private)
data/processed/           Cleaned CSV output
notebooks/                Exploratory analysis notebook
src/                      Python cleaning and analysis modules
sql/                      Oracle DDL, load template, queries and views
dashboard/                Power BI build guide
reports/                  Data-quality report and business insights
tests/                    Basic automated tests
docs/                     Problem statement and data model
main.py                   Run the Python pipeline
requirements.txt           Python dependencies
```

## 3. Dataset
The project expects a retail sales CSV at `data/raw/sales_data.csv`.

Recommended canonical columns:
- `transaction_id`: unique transaction/order-line identifier
- `sale_date`: transaction date
- `product_id`: product identifier
- `product_name`: product name
- `quantity`: units sold
- `unit_price`: price per unit
- `region`: sales region

Optional columns such as `customer_id`, `category`, `country`, and `discount` are retained by the cleaning script when present.

You may use a Kaggle retail sales dataset, but check its license and map its original column names to the canonical names above before running the pipeline. Do not claim a dataset source or license unless you have verified it.

## 4. Setup in VS Code
```bash
python -m venv .venv
```
Activate the environment:

Windows PowerShell:
```powershell
.venv\Scripts\Activate.ps1
```
macOS/Linux:
```bash
source .venv/bin/activate
```

Install dependencies:
```bash
pip install -r requirements.txt
```

Put your source file at `data/raw/sales_data.csv`, then run:
```bash
python main.py
```

The cleaned file and summary outputs are written to `data/processed/`.

## 5. Data rules
- Trim whitespace from text fields.
- Parse dates consistently.
- Convert quantity and unit price to numeric values.
- Remove exact duplicate rows.
- Flag missing required fields.
- Flag non-positive quantities and negative prices rather than silently treating them as valid sales.
- Calculate `sales_amount = quantity * unit_price`.
- Review flagged rows before excluding them from business reporting.

## 6. KPI definitions
| KPI | Definition |
|---|---|
| Total Sales | Sum of `sales_amount` for valid sales rows |
| Total Orders | Count of distinct `transaction_id` values |
| Quantity Sold | Sum of `quantity` |
| Average Order Value | Total Sales / Total Orders |
| Monthly Sales | Total Sales grouped by calendar month |
| Regional Sales | Total Sales grouped by region |
| Product Sales | Total Sales grouped by product |

If the dataset contains multiple lines per order, use distinct transaction IDs for Total Orders. Confirm that the dataset's transaction identifier represents an order and not an individual line.

## 7. Oracle SQL
Run scripts in `sql/` in numeric order. `02_insert_data.sql` is a load template: import the cleaned CSV into the staging table using Oracle SQL Developer's Import Data wizard, then execute the merge statement. Adjust data types or column mappings if your dataset differs.

## 8. Power BI
Follow `dashboard/powerbi_dashboard_instructions.md` to import the cleaned CSV or connect to the Oracle view. Create KPI cards, monthly trend, regional chart, top-products chart, and slicers for date, region, and category.

## 9. Validation / acceptance criteria
- Reconcile input and output row counts, documenting removed duplicates and invalid records.
- Confirm the top 10 products match the SQL result.
- Confirm monthly sales match the SQL result.
- Confirm total sales in Python, Oracle, and Power BI differ by no more than 0.1% after applying the same filters and data rules.
- Include at least 5 KPIs and 3 slicers in the dashboard.

## 10. Suggested GitHub workflow
```bash
git init
git add .
git commit -m "Initial sales performance dashboard project"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/Sales-Performance-Dashboard.git
git push -u origin main
```

Replace the remote URL with your own GitHub repository URL. Do not commit passwords, database credentials, private data, or large licensed datasets.
