
CREATE DATABASE IF NOT EXISTS revivo_db;
USE revivo_db;

CREATE TABLE IF NOT EXISTS products (
    product_id INT AUTO_INCREMENT PRIMARY KEY,
    product_name VARCHAR(100) NOT NULL,
    brand VARCHAR(100),
    model_number VARCHAR(100),
    category VARCHAR(50),
    purchase_date DATE,
    warranty_expiry DATE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS maintenance_records (
    maintenance_id INT AUTO_INCREMENT PRIMARY KEY,
    product_id INT,
    task_name VARCHAR(150) NOT NULL,
    maintenance_date DATE,
    next_due_date DATE,
    notes TEXT,
    CONSTRAINT fk_maintenance_product
        FOREIGN KEY (product_id)
        REFERENCES products(product_id)
        ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS repair_records (
    repair_id INT AUTO_INCREMENT PRIMARY KEY,
    product_id INT,
    issue_description TEXT NOT NULL,
    repair_date DATE,
    repair_cost DECIMAL(10,2) DEFAULT 0.00,
    repair_notes TEXT,
    CONSTRAINT fk_repair_product
        FOREIGN KEY (product_id)
        REFERENCES products(product_id)
        ON DELETE CASCADE
);
