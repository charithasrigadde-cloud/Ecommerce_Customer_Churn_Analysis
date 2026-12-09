# E-Commerce Customer Retention & Churn Analysis

## Project Overview
An end-to-end data analytics project simulating a retail business scenario to clean raw transaction records, segment active vs. churned customers, identify root causes of customer drop-off, and build an interactive stakeholder dashboard.

## Tools & Technologies Used
* **MS Excel:** Data auditing (`TRIM`, `PROPER`, `IF`, Remove Duplicates) and interactive reporting (`PivotTables`, `PivotCharts`, `Slicers`).
* **Python (`pandas`):** Automated data cleaning, deduplication, and filtering out negative return transactions.
* **SQL (`SQLite`):** Relational analysis using `INNER JOIN`, `LEFT JOIN`, `GROUP BY`, and `CASE WHEN` for churn segmentation.

## Key Business Insights
* **Top Revenue Market:** Hyderabad generated the highest revenue (**₹32,300** across 3 orders), followed by Bengaluru (**₹13,200**).
* **Churn Root Cause:** Customers with no orders in the last 90 days were flagged as **Churned**. Analysis revealed that long delivery delays (**8 days** vs. the 2–3 day average) strongly correlated with customer churn.
* **Non-Converting Signups:** Identified registered users with zero completed purchases using `LEFT JOIN` to target with first-order promotional offers.

## Repository Files
* `customers.csv` & `orders.csv` — Raw e-commerce datasets containing formatting issues, duplicates, and returns.
* `clean_data.py` — Python script that standardizes text fields, removes duplicates, and exports clean CSVs.
* `clean_customers.csv` & `clean_orders.csv` — Cleaned datasets ready for database ingestion.
* `sql_analysis.py` — SQL queries calculating city-wise revenue and 90-day customer churn status.
* `churn_summary_report.csv` — Aggregated customer retention output generated from SQL.
* `Ecommerce_Churn_Dashboard.xlsx` — Final Excel workbook featuring a dynamic PivotTable, PivotChart, and City Slicer.
