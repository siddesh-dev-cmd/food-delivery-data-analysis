import pandas as pd

# Load data
# Load data
customers = pd.read_csv("data/customers.csv")
restaurants = pd.read_csv("data/restaurants.csv")
orders = pd.read_csv("data/orders.csv")
order_items = pd.read_csv("data/order_items.csv")

# Remove duplicates
customers.drop_duplicates(inplace=True)
restaurants.drop_duplicates(inplace=True)
orders.drop_duplicates(inplace=True)
order_items.drop_duplicates(inplace=True)

# Handle missing values
customers.fillna("Unknown", inplace=True)
restaurants.fillna("Unknown", inplace=True)
orders.fillna(0, inplace=True)
order_items.fillna(0, inplace=True)

# Convert date
orders['order_date'] = pd.to_datetime(orders['order_date'])

# Save cleaned data
customers.to_csv("data/customers_cleaned.csv", index=False)
restaurants.to_csv("data/restaurants_cleaned.csv", index=False)
orders.to_csv("data/orders_cleaned.csv", index=False)
order_items.to_csv("data/order_items_cleaned.csv", index=False)

print("✅ Data Cleaning Completed Successfully")
