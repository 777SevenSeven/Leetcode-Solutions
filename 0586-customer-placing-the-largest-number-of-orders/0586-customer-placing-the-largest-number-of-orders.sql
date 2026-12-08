# Write your MySQL query statement below
SELECT customer_number
FROM Orders
GROUP BY customer_number
HAVING COUNT(order_number) = (
    SELECT MAX(total_orders)
    FROM (
        SELECT COUNT(order_number) AS total_orders
        FROM Orders
        GROUP BY customer_number
    ) AS customer_orders
);