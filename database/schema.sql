CREATE DATABASE IF NOT EXISTS inventory_hackathon;
USE inventory_hackathon;

CREATE TABLE IF NOT EXISTS Products (
    id INT PRIMARY KEY AUTO_INCREMENT,
    sku VARCHAR(50) UNIQUE NOT NULL,
    product_name VARCHAR(150) NOT NULL,
    category VARCHAR(100) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS Locations (
    id INT PRIMARY KEY AUTO_INCREMENT,
    location_code VARCHAR(50) UNIQUE NOT NULL,
    location_name VARCHAR(150) NOT NULL,
    location_type VARCHAR(50) NOT NULL
);

CREATE TABLE IF NOT EXISTS Inventory (
    id INT PRIMARY KEY AUTO_INCREMENT,
    product_id INT NOT NULL,
    warehouse_id INT,
    fulfilment_centre_id INT,
    dark_store_id INT,
    current_location_id INT,
    seller_inventory VARCHAR(50),
    current_stock INT NOT NULL DEFAULT 0,
    daily_demand INT NOT NULL DEFAULT 0,
    safety_stock INT NOT NULL DEFAULT 0,
    status VARCHAR(50) NOT NULL,
    FOREIGN KEY (product_id) REFERENCES Products(id),
    FOREIGN KEY (warehouse_id) REFERENCES Locations(id),
    FOREIGN KEY (fulfilment_centre_id) REFERENCES Locations(id),
    FOREIGN KEY (dark_store_id) REFERENCES Locations(id),
    FOREIGN KEY (current_location_id) REFERENCES Locations(id)
);

CREATE INDEX idx_inventory_product ON Inventory(product_id);
CREATE INDEX idx_inventory_current_location ON Inventory(current_location_id);

CREATE TABLE IF NOT EXISTS Sales (
    id INT PRIMARY KEY AUTO_INCREMENT,
    product_id INT NOT NULL,
    month VARCHAR(20) NOT NULL,
    sales_units INT NOT NULL,
    revenue DECIMAL(12,2) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (product_id) REFERENCES Products(id)
);

CREATE INDEX idx_sales_product ON Sales(product_id);

CREATE TABLE IF NOT EXISTS Transfers (
    id INT PRIMARY KEY AUTO_INCREMENT,
    product_id INT NOT NULL,
    from_location VARCHAR(50) NOT NULL,
    to_location VARCHAR(50) NOT NULL,
    quantity INT NOT NULL,
    transfer_cost DECIMAL(12,2) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (product_id) REFERENCES Products(id)
);

CREATE TABLE IF NOT EXISTS Recommendations (
    id INT PRIMARY KEY AUTO_INCREMENT,
    product_id INT NOT NULL,
    current_location VARCHAR(50) NOT NULL,
    recommended_location VARCHAR(50) NOT NULL,
    quantity_to_move INT NOT NULL,
    estimated_transfer_cost DECIMAL(12,2) NOT NULL,
    estimated_holding_saving DECIMAL(12,2) NOT NULL,
    expected_delivery_improvement VARCHAR(20) NOT NULL,
    priority VARCHAR(20) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (product_id) REFERENCES Products(id)
);

CREATE TABLE IF NOT EXISTS Users (
    id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    role VARCHAR(50) NOT NULL DEFAULT 'analyst',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
