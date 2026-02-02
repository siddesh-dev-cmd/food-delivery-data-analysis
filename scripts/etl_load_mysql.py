import pandas as pd
import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

conn = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME")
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
