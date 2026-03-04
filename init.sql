
CREATE DATABASE IF NOT EXISTS myflaskapp;
USE myflaskapp;

CREATE TABLE IF NOT EXISTS users (
    id int NOT NULL AUTO_INCREMENT PRIMARY KEY,
    name varchar(255),
    email varchar(255),
    username varchar(255),
    password varchar(255)
);

INSERT INTO users VALUES(null, "juan", "juan@gmail.com", "juan", "123"),
    (null, "maria", "maria@gmail.com", "maria", "456");

CREATE DATABASE IF NOT EXISTS myflaskapp_products;
USE myflaskapp_products;

CREATE TABLE IF NOT EXISTS products (
    id int NOT NULL AUTO_INCREMENT PRIMARY KEY,
    name varchar(255) NOT NULL,
    price float NOT NULL,
    quantity int NOT NULL
);

INSERT INTO products VALUES(null, "Laptop", 999.99, 10),
    (null, "Mouse", 29.99, 50),
    (null, "Keyboard", 59.99, 30),
    (null, "Monitor", 399.99, 15);

CREATE DATABASE IF NOT EXISTS myflaskapp_orders;
USE myflaskapp_orders;

CREATE TABLE IF NOT EXISTS orders (
    id int NOT NULL AUTO_INCREMENT PRIMARY KEY,
    username varchar(255),
    email varchar(255),
    total float,
    products_json text,
    created_at datetime DEFAULT CURRENT_TIMESTAMP
);
