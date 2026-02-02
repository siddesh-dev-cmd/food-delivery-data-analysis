import pandas as pd
import mysql.connector
import matplotlib.pyplot as plt
import os
from dotenv import load_dotenv

load_dotenv()

conn = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME")
)

query = """
SELECT city, COUNT(o.order_id) AS total_orders
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
GROUP BY city
"""

df = pd.read_sql(query, conn)

plt.figure()
plt.bar(df['city'], df['total_orders'])
plt.title("Orders by City")
plt.xlabel("City")
plt.ylabel("Total Orders")
plt.show()
