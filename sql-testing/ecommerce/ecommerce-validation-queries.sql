-- QA SQL Validation Queries for E-Commerce Application

-- 1. Validate active products
SELECT product_id, product_name, price, is_active
FROM products
WHERE is_active = TRUE;

-- 2. Validate product price should not be zero or negative
SELECT product_id, product_name, price
FROM products
WHERE price <= 0;

-- 3. Validate successful orders
SELECT order_id, user_id, order_status, total_amount
FROM orders
WHERE order_status = 'SUCCESS';

-- 4. Validate order total should match order item total
SELECT o.order_id, o.total_amount, SUM(oi.quantity * oi.item_price) AS calculated_total
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
GROUP BY o.order_id, o.total_amount
HAVING o.total_amount <> SUM(oi.quantity * oi.item_price);

-- 5. Validate payment status for successful orders
SELECT o.order_id, o.order_status, p.payment_status
FROM orders o
JOIN payments p ON o.order_id = p.order_id
WHERE o.order_status = 'SUCCESS'
AND p.payment_status <> 'PAID';
