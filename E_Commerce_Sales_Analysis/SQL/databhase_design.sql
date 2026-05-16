Create DATABASE e_commerce;
USE e_commerce;

CREATE TABLE customers(
c_id int PRIMARY KEY,
name VARCHAR(50),
city VARCHAR(50),2
signup_date DATE);

CREATE TABLE products(
p_id INT PRIMARY KEY,
p_name VARCHAR(50),
category VARCHAR(50),
price INT);

CREATE TABLE orders(
o_id INT PRIMARY KEY,
c_id INT,
o_date DATE);

CREATE TABLE order_items(
o_item_id INT PRIMARY KEY,
o_id INT,
p_id INT,
quantity INT);

ALTER TABLE orders ADD FOREIGN KEY(c_id) REFERENCES customers(c_id);
ALTER TABLE order_items ADD FOREIGN KEY(o_id) REFERENCES orders(o_id);
ALTER TABLE order_items ADD FOREIGN KEY(p_id) REFERENCES products(p_id);
