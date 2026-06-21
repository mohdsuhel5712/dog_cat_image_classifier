CREATE DATABASE catdog_db;

USE catdog_db;

CREATE TABLE predictions(
    id INT AUTO_INCREMENT PRIMARY KEY,
    image_name VARCHAR(255),
    prediction VARCHAR(50),
    confidence FLOAT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);