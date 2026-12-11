-- First import data/processed/sales_cleaned.csv into SALES_STAGING
-- using Oracle SQL Developer: right-click table > Import Data.
-- Ensure SALE_DATE is loaded as an Oracle DATE.

MERGE INTO sales_fact target
USING (
    SELECT transaction_id, sale_date, product_id, product_name,
           quantity, unit_price, region, sales_amount
    FROM sales_staging
) source
ON (
    target.transaction_id = source.transaction_id
    AND target.product_id = source.product_id
    AND target.sale_date = source.sale_date
)
WHEN NOT MATCHED THEN
INSERT (
    transaction_id, sale_date, product_id, product_name,
    quantity, unit_price, region, sales_amount
)
VALUES (
    source.transaction_id, source.sale_date, source.product_id,
    source.product_name, source.quantity, source.unit_price,
    source.region, source.sales_amount
);

COMMIT;
