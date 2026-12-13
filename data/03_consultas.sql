
USE cafeteria;

-- 1. Mostrar todos los clientes
SELECT *
FROM clientes;


-- 2. Mostrar todos los productos
SELECT *
FROM productos;


-- 3. Consultar productos de una categoria
SELECT nombre, precio, categoria
FROM productos
WHERE categoria = 'Bebidas';


-- 4. Mostrar productos ordenados por precio
SELECT nombre, precio
FROM productos
ORDER BY precio DESC;


-- 5. Consultar los pedidos con el nombre del cliente
SELECT
    p.id_pedido,
    c.nombre AS cliente,
    p.fecha
FROM pedidos p
INNER JOIN clientes c
    ON p.id_cliente = c.id_cliente;


-- 6. Mostrar los pedidos con el empleado que los atendio
SELECT
    p.id_pedido,
    c.nombre AS cliente,
    e.nombre AS empleado,
    p.fecha
FROM pedidos p
INNER JOIN clientes c
    ON p.id_cliente = c.id_cliente
INNER JOIN empleados e
    ON p.id_empleado = e.id_empleado;


-- 7. Calcular el total de cada pedido
SELECT
    dp.id_pedido,
    SUM(dp.cantidad * dp.precio_unitario) AS total_pedido
FROM detalle_pedido dp
GROUP BY dp.id_pedido;


-- 8. Mostrar el detalle completo de los pedidos
SELECT
    p.id_pedido,
    c.nombre AS cliente,
    pr.nombre AS producto,
    dp.cantidad,
    dp.precio_unitario,
    (dp.cantidad * dp.precio_unitario) AS subtotal
FROM detalle_pedido dp
INNER JOIN pedidos p
    ON dp.id_pedido = p.id_pedido
INNER JOIN clientes c
    ON p.id_cliente = c.id_cliente
INNER JOIN productos pr
    ON dp.id_producto = pr.id_producto;


-- 9. Consultar cuantos pedidos ha realizado cada cliente
SELECT
    c.id_cliente,
    c.nombre,
    COUNT(p.id_pedido) AS total_pedidos
FROM clientes c
LEFT JOIN pedidos p
    ON c.id_cliente = p.id_cliente
GROUP BY c.id_cliente, c.nombre;


-- 10. Mostrar los productos que nunca se han vendido
SELECT
    pr.id_producto,
    pr.nombre,
    pr.precio
FROM productos pr
LEFT JOIN detalle_pedido dp
    ON pr.id_producto = dp.id_producto
WHERE dp.id_producto IS NULL;



