import sqlite3
import pandas as pd

# 1. Create a temporary SQL database and load clean CSV files as tables
conn = sqlite3.connect(":memory:")
pd.read_csv("clean_customers.csv").to_sql("customers", conn, index=False)
pd.read_csv("clean_orders.csv").to_sql("orders", conn, index=False)

# QUERY 1: Total Revenue & Average Order Value (AOV) by City
query_1 = """
SELECT 
    c.city,
    COUNT(o.order_id) AS total_orders,
    SUM(o.amount) AS total_revenue,
    ROUND(AVG(o.amount), 2) AS avg_order_value
FROM customers c
INNER JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.city
ORDER BY total_revenue DESC;
"""

# QUERY 2: Customer Retention & Churn Status (No order in last 90 days)
query_2 = """
SELECT 
    c.customer_id,
    c.customer_name,
    c.city,
    COUNT(o.order_id) AS order_count,
    MAX(o.order_date) AS last_order_date,
    ROUND(AVG(o.delivery_days), 1) AS avg_delivery_days,
    CASE 
        WHEN COUNT(o.order_id) = 0 THEN 'Never Ordered'
        WHEN julianday('2026-12-09') - julianday(MAX(o.order_date)) > 90 THEN 'Churned'
        ELSE 'Active'
    END AS customer_status
FROM customers c
LEFT JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.customer_name, c.city
ORDER BY order_count DESC;
"""

print("=== QUERY 1: REVENUE BY CITY ===")
print(pd.read_sql_query(query_1, conn))

print("\n=== QUERY 2: CUSTOMER CHURN & RETENTION ===")
df_churn = pd.read_sql_query(query_2, conn)
print(df_churn)

# 3. Export final report for Excel Dashboard (Step 4)
df_churn.to_csv("churn_summary_report.csv", index=False)
print("\nSaved churn_summary_report.csv successfully!")