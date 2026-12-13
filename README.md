### Sistema de Gestión de una Cafetería

1. ------Descripción del proyecto ----------

Este proyecto consistio en el desarrollo de un sistema de gestión para una cafetería, enfocado en el registro y administración de clientes, empleados, productos y pedidos, lo cual el sistema nos permitio alamacenar con una facilidad la informacion  en una base de datos MySQL y realizar operaciones mediante una API desarrollada con FastAPI. También incluye consultas SQL para obtener información importante sobre las ventas, los productos más vendidos, los clientes y el desempeño de los empleados.


Objetivo

Desarrollar un sistema que permita administrar las operaciones principales de una cafetería mediante una base de datos  y una API que facilite la consulta, creación, actualización y eliminación de registros.

2. ---- Modelo entidad-relación -------

La base de datos está formada por cinco tablas relacionadas entre sí mediante claves primarias (PK) y claves foráneas (FK)

![Modelo entidad-relación](Model/modelo_E-R.png)

### Descripción de las tablas

#clientes: almacena la información de los clientes, como nombre, teléfono y correo electrónico

#empleados: contiene los datos de los empleados y su puesto

#productos: almacena los productos disponibles en la cafetería, incluyendo su nombre, precio y categoría

#pedidos: registra los pedidos realizados, relacionando al cliente que lo solicita y al empleado que lo atiende

#detalle_pedido: almacena los productos incluidos en cada pedido, su cantidad y precio unitario


Relaciones entre las tablas

clientes -> pedidos: relación uno a muchos (1:N)
empleados -> pedidos: relación uno a muchos (1:N)
pedidos -> detalle_pedido: relación uno a muchos (1:N)
productos -> detalle_pedido: relación uno a muchos (1:N)



1. Tabla clientes

id_cliente	INT	            Identificador único del cliente (PK)
nombre	    VARCHAR(100)	Nombre del cliente
telefono	VARCHAR(15)	    Numero telefónico
correo	   VARCHAR(100)	     Correo electrónico

2. Tabla empleados

id_empleado	 INT	         Identificador único del empleado (PK)
nombre	   VARCHAR(100)	    Nombre del empleado
puesto	   VARCHAR(50)	   Puesto que desempeña

3. Tabla productos

id_producto	 INT	I       dentificador único del producto (PK)
nombre	    VARCHAR(100)	Nombre del producto
precio	    DECIMAL(10,2)	Precio del producto
categoria   VARCHAR(50)	    Categoría a la que pertenece

4. Tabla pedidos

id_pedido	INT	   Identificador único del pedido (PK)
id_cliente	INT	   Identificador del cliente (FK)
id_empleado	INT	   Identificador del empleado (FK)
fecha	  DATETIME	Fecha y hora en que se realizó el pedido

5. Tabla detalle_pedido

id_detalle	INT	Identificador único del detalle (PK)
id_pedido	INT	Identificador del pedido (FK)
id_producto	INT	Identificador del producto (FK)
cantidad	INT	Cantidad de productos solicitados
precio_unitario	DECIMAL(10,2)	Precio de cada unidad del producto





### 3. Consultas SQL (03_consultas.sql)

Estas consultas se pueden ejecutar directamente en phpMyAdmin o en cualquier cliente MySQL. Del 1 al 4 son consultas básicas; del 5 al 10 usan JOIN, funciones de agregación y agrupaciones.

1. Mostrar todos los clientes

SELECT * FROM clientes;

Devuelve todos los registros y columnas de la tabla clientes

2. Mostrar todos los productos

SELECT * FROM productos;

Lista el catálogo completo de productos con su precio y categorí

3. Consultar productos de una categoría

SELECT nombre, precio, categoria
FROM productos
WHERE categoria = 'Bebidas';

Filtra con WHERE y muestra solo los productos de la categoría Bebidas

4. Mostrar productos ordenados por precio

SELECT nombre, precio
FROM productos
ORDER BY precio DESC;

Ordena los productos del más caro al más barato con ORDER BY ... DES

5. Consultar los pedidos con el nombre del cliente

SELECT p.id_pedido, c.nombre AS cliente, p.fecha
FROM pedidos p
INNER JOIN clientes c ON p.id_cliente = c.id_cliente;

Une pedidos con clientes mediante INNER JOIN para mostrar el nombre del cliente en lugar de solo su ID

6. Mostrar los pedidos con el empleado que los atendio

SELECT p.id_pedido, c.nombre AS cliente, e.nombre AS empleado, p.fecha
FROM pedidos p
INNER JOIN clientes c ON p.id_cliente = c.id_cliente
INNER JOIN empleados e ON p.id_empleado = e.id_empleado;

Une tres tablas (pedidos, clientes, empleados) para ver quien compro y quien atendio cada pedido

7. Calcular el total de cada pedido

SELECT dp.id_pedido,
       SUM(dp.cantidad * dp.precio_unitario) AS total_pedido
FROM detalle_pedido dp
GROUP BY dp.id_pedido;

Multiplica cantidad por precio en cada renglon y los suma por pedido con SUM y GROUP BY

8. Mostrar el detalle completo de los pedidos

SELECT p.id_pedido, c.nombre AS cliente, pr.nombre AS producto,
       dp.cantidad, dp.precio_unitario,
       (dp.cantidad * dp.precio_unitario) AS subtotal
FROM detalle_pedido dp
INNER JOIN pedidos p ON dp.id_pedido = p.id_pedido
INNER JOIN clientes c ON p.id_cliente = c.id_cliente
INNER JOIN productos pr ON dp.id_producto = pr.id_producto;

Combina cuatro tablas para obtener, renglón por renglón, qué cliente pidió qué producto, en qué cantidad y con qué subtotal
Funciona como un "ticket" de todos los pedidos

9. Consultar cuántos pedidos ha realizado cada cliente
sql
SELECT c.id_cliente, c.nombre, COUNT(p.id_pedido) AS total_pedidos
FROM clientes c
LEFT JOIN pedidos p ON c.id_cliente = p.id_cliente
GROUP BY c.id_cliente, c.nombre;

Usa LEFT JOIN para que aparezcan también los clientes sin pedidos (con 0). COUNT cuenta los pedidos de cada cliente

10. Mostrar los productos que nunca se han vendido
sql
SELECT pr.id_producto, pr.nombre, pr.precio
FROM productos pr
LEFT JOIN detalle_pedido dp ON pr.id_producto = dp.id_producto
WHERE dp.id_producto IS NULL;

El LEFT JOIN + WHERE ... IS NULL encuentra los productos que no tienen ningún renglón en detalle_pedido. Con los datos de prueba actuales todos los productos se han vendido, así que el resultado es vacío

### 4. Consultas de la API  (/consultas)

El sistema incluye diez consultas que permiten obtener información útil para la administración de la cafeteria

1	GET /consultas/productos-mas-vendidos	Top 5 productos mas vendidos
2	GET /consultas/ventas-por-dia	Ventas totales por dia
3	GET /consultas/mejores-clientes	Top 5 clientes que mas gastan
4	GET /consultas/ventas-por-empleado	Desempeño de cada empleado
5	GET /consultas/ingresos-por-categoria	Ingresos por categoría de producto
6	GET /consultas/ticket/{id_pedido}	Ticket completo de un pedido
7	GET /consultas/clientes-sin-pedidos	Clientes que nunca han comprado
8	GET /consultas/pedidos-sobre-promedio	Pedidos cuyo total supera el promedio
9	GET /consultas/productos-sin-ventas	Productos que nunca se han vendido
10	GET /consultas/ventas-por-mes	Ventas agrupadas por mes




4. ----------------Como ejecutar el proyecto

# 1. Clonar el repositorio
git clone <URL-DEL-REPOSITORIO>
cd <carpeta-del-proyecto>

# 2. Levantar los contenedores
docker compose up -d --build

# 3. Ver que todo esté corriendo
docker compose ps

--------------------------------------------------------------------------------------------------
Servicios disponibles
Servicio|	               URL | Puerto	                         | Descripción
API (FastAPI)	          http://localhost:8001	                      API REST
 interactiva (Swagger)	  http://localhost:8001/docs	               Probar todos los endpoints
phpMyAdmin          	   http://localhost:8180	                    Administrar la base de datos



4.1- Reiniciar la base de datos desde cero
Si se cambia los scripts de init/, hay que borrar el volumen para que se vuelvan a ejecutar:

#bash
#docker compose down -v
#docker compose up -d --build
