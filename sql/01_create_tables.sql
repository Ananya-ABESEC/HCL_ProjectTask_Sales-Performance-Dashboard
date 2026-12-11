-- Oracle SQL: create a staging table for the canonical cleaned CSV.
-- Adjust VARCHAR2 lengths and NUMBER precision to suit your dataset.
CREATE TABLE sales_staging (
    transaction_id VARCHAR2(100),
    sale_date       DATE,
    product_id      VARCHAR2(100),
    product_name    VARCHAR2(255),
    quantity        NUMBER(12,2),
    unit_price      NUMBER(12,2),
    region          VARCHAR2(100),
    sales_amount    NUMBER(14,2)
);

CREATE TABLE sales_fact (
    transaction_id VARCHAR2(100) NOT NULL,
    sale_date       DATE NOT NULL,
    product_id      VARCHAR2(100) NOT NULL,
    product_name    VARCHAR2(255) NOT NULL,
    quantity        NUMBER(12,2) NOT NULL,
    unit_price      NUMBER(12,2) NOT NULL,
    region          VARCHAR2(100) NOT NULL,
    sales_amount    NUMBER(14,2) NOT NULL,
    CONSTRAINT sales_fact_pk PRIMARY KEY (transaction_id, product_id, sale_date)
);
