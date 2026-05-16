use e_commerce;

--  top customers
SELECT customers.c_id, customers.name, COUNT(orders.o_id) AS total_order FROM customers join orders ON customers.c_id = orders.c_id 
GROUP BY customers.c_id, customers.name ORDER BY total_order DESC LIMIT 4;

-- top products
SELECT products.p_id, products.p_name, COUNT(order_items.o_item_id) AS total_items FROM  products JOIN order_items 
ON products.p_id = order_items.p_id GROUP BY products.p_id , products.p_name ORDER BY total_items DESC LIMIT 5;

-- total revenue 
SELECT products.p_id, products.p_name, SUM(order_items.quantity) AS total_quantity, SUM(products.price * order_items.quantity)
AS revenue  FROM products JOIN order_items ON products.p_id = order_items.p_id GROUP BY products.p_id, products.p_name ORDER BY revenue DESC;

-- highest sales monthes 
SELECT MONTHNAME(orders.o_date) AS months, SUM(products.price * order_items.quantity) AS total_sales FROM orders JOIN 
order_items ON orders.o_id = order_items.o_id JOIN products ON products.p_id = order_items.p_id GROUP BY MONTHNAME(orders.o_date) 
ORDER BY total_sales DESC;

-- most popular category
SELECT products.category, SUM(order_items.quantity) AS total_quantity FROM products  JOIN order_items ON 
products.p_id = order_items.p_id GROUP BY products.category ORDER BY total_quantity DESC;

-- average order value
SELECT ROUND(SUM(products.price * order_items.quantity) / COUNT(DISTINCT orders.o_id), 2) AS avg_order_value FROM orders JOIN 
order_items ON orders.o_id = order_items.o_id JOIN products ON order_items.p_id = products.p_id;

-- repeated customers
SELECT customers.c_id, customers.name, COUNT(orders.o_id) AS total_orders FROM orders JOIN customers 
ON orders.c_id = customers.c_id GROUP BY customers.c_id, customers.name HAVING count(orders.o_id) > 1;