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
