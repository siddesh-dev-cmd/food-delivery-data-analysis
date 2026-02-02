import pandas as pd
import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="India@11",
    database="food_delivery"
)
cursor = conn.cursor()

def load_csv(file, table):
    df = pd.read_csv(file)
    for _, row in df.iterrows():
        placeholders = ",".join(["%s"] * len(row))
        sql = f"INSERT INTO {table} VALUES ({placeholders})"
        cursor.execute(sql, tuple(row))
    conn.commit()

load_csv("data/customers_cleaned.csv", "customers")
load_csv("data/restaurants_cleaned.csv", "restaurants")
load_csv("data/orders_cleaned.csv", "orders")
load_csv("data/order_items_cleaned.csv", "order_items")

print("✅ Data Loaded into MySQL Successfully")
