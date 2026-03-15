
CREATE TABLE sales (
    order_id INT PRIMARY KEY,
    customer VARCHAR(100),
    city VARCHAR(100),
    product VARCHAR(100),
    price FLOAT,
    quantity INT,
    order_date DATE,
    total_value FLOAT
);
