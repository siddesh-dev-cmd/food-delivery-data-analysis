import pandas as pd
import mysql.connector
import matplotlib.pyplot as plt

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="India@11",
    database="food_delivery"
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
