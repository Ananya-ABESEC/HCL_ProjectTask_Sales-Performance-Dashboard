-- 1. KPI overview
SELECT
    ROUND(SUM(sales_amount), 2) AS total_sales,
    COUNT(DISTINCT transaction_id) AS total_orders,
    ROUND(SUM(quantity), 2) AS quantity_sold,
    ROUND(SUM(sales_amount) / NULLIF(COUNT(DISTINCT transaction_id), 0), 2)
        AS average_order_value
FROM sales_fact;

-- 2. Monthly sales trend
SELECT TO_CHAR(sale_date, 'YYYY-MM') AS sale_month,
       ROUND(SUM(sales_amount), 2) AS monthly_sales
FROM sales_fact
GROUP BY TO_CHAR(sale_date, 'YYYY-MM')
ORDER BY sale_month;

-- 3. Top 10 products
SELECT product_id, product_name, ROUND(SUM(sales_amount), 2) AS total_sales,
       SUM(quantity) AS units_sold
FROM sales_fact
GROUP BY product_id, product_name
ORDER BY total_sales DESC
FETCH FIRST 10 ROWS ONLY;

-- 4. Regional performance
SELECT region, ROUND(SUM(sales_amount), 2) AS total_sales,
       COUNT(DISTINCT transaction_id) AS total_orders
FROM sales_fact
GROUP BY region
ORDER BY total_sales DESC;

-- 5. Running monthly revenue (analytic/window function)
WITH monthly AS (
    SELECT TRUNC(sale_date, 'MM') AS month_start,
           SUM(sales_amount) AS monthly_sales
    FROM sales_fact
    GROUP BY TRUNC(sale_date, 'MM')
)
SELECT TO_CHAR(month_start, 'YYYY-MM') AS sale_month,
       monthly_sales,
       SUM(monthly_sales) OVER (ORDER BY month_start) AS running_sales
FROM monthly
ORDER BY month_start;

-- 6. Reconciliation total
SELECT COUNT(*) AS row_count,
       ROUND(SUM(sales_amount), 2) AS total_sales
FROM sales_fact;
