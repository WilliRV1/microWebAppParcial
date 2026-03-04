CREATE TABLE IF NOT EXISTS orders (
    id int NOT NULL AUTO_INCREMENT PRIMARY KEY,
    username varchar(255),
    email varchar(255),
    total float,
    products_json text,
    created_at datetime DEFAULT CURRENT_TIMESTAMP
);
