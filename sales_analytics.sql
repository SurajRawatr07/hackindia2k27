
-- SQL for Analytics Project
-- Sales Performance Analysis

CREATE TABLE customers (
    customer_id INT PRIMARY KEY,
    customer_name VARCHAR(100),
    city VARCHAR(50)
);

CREATE TABLE orders (
    order_id INT PRIMARY KEY,
    customer_id INT,
    order_date DATE,
    amount DECIMAL(10,2),
    status VARCHAR(20),
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
);

INSERT INTO customers VALUES
(1, 'Aarav', 'Delhi'),
(2, 'Diya', 'Mumbai'),
(3, 'Kabir', 'Bangalore'),
(4, 'Meera', 'Delhi'),
(5, 'Riya', 'Pune');

INSERT INTO orders VALUES
(101, 1, '2026-01-10', 5000, 'Completed'),
(102, 2, '2026-01-12', 7500, 'Completed'),
(103, 1, '2026-02-05', 3000, 'Completed'),
(104, 3, '2026-02-15', 9000, 'Pending'),
(105, 4, '2026-03-01', 6500, 'Completed'),
(106, 5, '2026-03-10', 4000, 'Completed'),
(107, 2, '2026-03-15', 2500, 'Cancelled');

-- 1. Total Revenue
SELECT SUM(amount) AS total_revenue
FROM orders
WHERE status = 'Completed';

-- 2. Customer-wise Sales
SELECT
    c.customer_name,
    COUNT(o.order_id) AS total_orders,
    SUM(o.amount) AS total_spent
FROM customers c
JOIN orders o
    ON c.customer_id = o.customer_id
WHERE o.status = 'Completed'
GROUP BY c.customer_name
ORDER BY total_spent DESC;

-- 3. City-wise Revenue
SELECT
    c.city,
    SUM(o.amount) AS revenue
FROM customers c
JOIN orders o
    ON c.customer_id = o.customer_id
WHERE o.status = 'Completed'
GROUP BY c.city
ORDER BY revenue DESC;

-- 4. Monthly Sales Analysis
SELECT
    EXTRACT(MONTH FROM order_date) AS sales_month,
    SUM(amount) AS monthly_revenue
FROM orders
WHERE status = 'Completed'
GROUP BY EXTRACT(MONTH FROM order_date)
ORDER BY sales_month;

-- 5. CTE for High-Value Customers
WITH CustomerSales AS (
    SELECT
        customer_id,
        SUM(amount) AS total_spent
    FROM orders
    WHERE status = 'Completed'
    GROUP BY customer_id
)
SELECT
    c.customer_name,
    cs.total_spent
FROM CustomerSales cs
JOIN customers c
    ON cs.customer_id = c.customer_id
WHERE cs.total_spent > 5000;

-- 6. Rank Customers Using Window Function
SELECT
    c.customer_name,
    SUM(o.amount) AS total_spent,
    RANK() OVER (
        ORDER BY SUM(o.amount) DESC
    ) AS customer_rank
FROM customers c
JOIN orders o
    ON c.customer_id = o.customer_id
WHERE o.status = 'Completed'
GROUP BY c.customer_name;
