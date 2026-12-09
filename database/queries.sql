
USE revivo_db;

-- 1. Products with warranties expiring within 90 days
SELECT *
FROM products
WHERE warranty_expiry BETWEEN CURDATE()
AND DATE_ADD(CURDATE(), INTERVAL 90 DAY);

-- 2. Overdue maintenance records
SELECT
    p.product_name,
    p.brand,
    m.task_name,
    m.next_due_date
FROM maintenance_records m
JOIN products p ON m.product_id = p.product_id
WHERE m.next_due_date < CURDATE();

-- 3. Total repair cost per product
SELECT
    p.product_id,
    p.product_name,
    p.brand,
    SUM(r.repair_cost) AS total_repair_cost
FROM products p
JOIN repair_records r ON p.product_id = r.product_id
GROUP BY p.product_id, p.product_name, p.brand;

-- 4. Repair history for all products
SELECT
    p.product_name,
    p.brand,
    r.issue_description,
    r.repair_date,
    r.repair_cost,
    r.repair_notes
FROM products p
LEFT JOIN repair_records r ON p.product_id = r.product_id;

-- 5. Product count by category
SELECT
    category,
    COUNT(*) AS total_products
FROM products
GROUP BY category;
