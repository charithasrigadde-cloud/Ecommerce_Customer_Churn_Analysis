import pandas as pd

# 1. Load raw CSV files
customers = pd.read_csv("customers.csv")
orders = pd.read_csv("orders.csv")

# 2. Clean text columns (remove extra spaces & fix capital letters)
customers["city"] = customers["city"].str.strip().str.title()
customers["customer_name"] = customers["customer_name"].str.strip().str.title()

# 3. Remove duplicate order rows
orders = orders.drop_duplicates(subset=["order_id"])

# 4. Keep only valid sales (remove negative return amounts)
valid_orders = orders[orders["amount"] > 0].copy()

# 5. Convert date columns to proper date format
customers["signup_date"] = pd.to_datetime(customers["signup_date"], format="mixed", dayfirst=True)
valid_orders["order_date"] = pd.to_datetime(valid_orders["order_date"], format="mixed", dayfirst=True)

# 6. Save cleaned files
customers.to_csv("clean_customers.csv", index=False)
valid_orders.to_csv("clean_orders.csv", index=False)

print("Success! Clean customers:", len(customers))
print("Success! Clean valid orders:", len(valid_orders))