-- Top cities by total orders
SELECT city, COUNT(o.order_id) AS total_orders
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
GROUP BY city
ORDER BY total_orders DESC;

-- Most popular food items
SELECT food_item, SUM(quantity) AS total_quantity
FROM order_items
GROUP BY food_item
ORDER BY total_quantity DESC;

-- Monthly revenue
SELECT MONTH(order_date) AS month, SUM(total_amount) AS revenue
FROM orders
GROUP BY MONTH(order_date);

-- Repeat customers
SELECT customer_id, COUNT(order_id) AS orders_count
FROM orders
GROUP BY customer_id
HAVING orders_count > 1;
