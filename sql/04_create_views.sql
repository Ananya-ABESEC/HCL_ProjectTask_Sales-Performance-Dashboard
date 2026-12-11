CREATE OR REPLACE VIEW vw_monthly_sales AS
SELECT TRUNC(sale_date, 'MM') AS month_start,
       ROUND(SUM(sales_amount), 2) AS total_sales,
       COUNT(DISTINCT transaction_id) AS total_orders
FROM sales_fact
GROUP BY TRUNC(sale_date, 'MM');

CREATE OR REPLACE VIEW vw_regional_sales AS
SELECT region,
       ROUND(SUM(sales_amount), 2) AS total_sales,
       COUNT(DISTINCT transaction_id) AS total_orders,
       SUM(quantity) AS quantity_sold
FROM sales_fact
GROUP BY region;

CREATE OR REPLACE VIEW vw_top_products AS
SELECT product_id, product_name,
       ROUND(SUM(sales_amount), 2) AS total_sales,
       SUM(quantity) AS quantity_sold,
       DENSE_RANK() OVER (ORDER BY SUM(sales_amount) DESC) AS sales_rank
FROM sales_fact
GROUP BY product_id, product_name;
