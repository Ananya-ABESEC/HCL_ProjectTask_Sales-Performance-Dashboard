# Data Model

## Initial analytical table: SALES_FACT
| Column | Type | Description |
|---|---|---|
| transaction_id | VARCHAR2(100) | Transaction/order identifier |
| sale_date | DATE | Date of sale |
| product_id | VARCHAR2(100) | Product identifier |
| product_name | VARCHAR2(255) | Product description |
| quantity | NUMBER(12,2) | Units sold |
| unit_price | NUMBER(12,2) | Price per unit |
| region | VARCHAR2(100) | Sales region |
| sales_amount | NUMBER(14,2) | quantity multiplied by unit_price |

## Grain and key
The intended grain is one product line per transaction. The example primary key is `(transaction_id, product_id, sale_date)`. Confirm this is unique in your actual dataset; if the source has a separate line identifier, use that as the key instead.

## Star-schema extension
For a larger submission, split the fact table into:
- `FACT_SALES`: transaction line measures and dimension keys
- `DIM_DATE`: date, month, quarter, year
- `DIM_PRODUCT`: product ID, name, category
- `DIM_REGION`: region and country

The starter SQL uses a single fact-style table to keep initial setup manageable.
