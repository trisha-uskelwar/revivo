
USE revivo_db;

INSERT INTO products (
    product_id, product_name, brand, model_number,
    category, purchase_date, warranty_expiry
)
VALUES (
    1, 'Refrigerator', 'Samsung', 'RT28C',
    'Appliance', '2025-01-15', '2027-01-15'
)
ON DUPLICATE KEY UPDATE
    product_name = VALUES(product_name),
    brand = VALUES(brand),
    model_number = VALUES(model_number),
    category = VALUES(category),
    purchase_date = VALUES(purchase_date),
    warranty_expiry = VALUES(warranty_expiry);

INSERT INTO maintenance_records (
    maintenance_id, product_id, task_name,
    maintenance_date, next_due_date, notes
)
VALUES (
    1, 1, 'Clean refrigerator coils',
    '2026-06-01', '2026-12-15',
    'Routine refrigerator coil cleaning'
)
ON DUPLICATE KEY UPDATE
    product_id = VALUES(product_id),
    task_name = VALUES(task_name),
    maintenance_date = VALUES(maintenance_date),
    next_due_date = VALUES(next_due_date),
    notes = VALUES(notes);

INSERT INTO repair_records (
    repair_id, product_id, issue_description,
    repair_date, repair_cost, repair_notes
)
VALUES (
    1, 1, 'Unusual cooling issue',
    '2026-08-10', 1200.00,
    'Technician inspected and serviced the cooling system'
)
ON DUPLICATE KEY UPDATE
    product_id = VALUES(product_id),
    issue_description = VALUES(issue_description),
    repair_date = VALUES(repair_date),
    repair_cost = VALUES(repair_cost),
    repair_notes = VALUES(repair_notes);
