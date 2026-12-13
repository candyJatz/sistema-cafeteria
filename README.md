# Sistema de Gestión de una Cafetería

## 1. Descripción del proyecto

Este proyecto consiste en el desarrollo de un sistema de gestión para una cafetería, enfocado en el registro y la administración de clientes, empleados, productos y pedidos.

El sistema permite almacenar y organizar la información mediante una base de datos MySQL, así como realizar diferentes operaciones a través de una API desarrollada con FastAPI.

Además, incluye consultas SQL que permiten obtener información importante sobre las ventas, los productos más vendidos, los clientes y el desempeño de los empleados.

### 1.1 Objetivo

Desarrollar un sistema que permita administrar las operaciones principales de una cafetería mediante una base de datos y una API que facilite la consulta, creación, actualización y eliminación de registros.

## 2. Modelo entidad-relación

La base de datos está formada por cinco tablas relacionadas entre sí mediante claves primarias (PK) y claves foráneas (FK).

![Modelo entidad-relación](Model/modelo_E-R.png)

### 2.1 Descripción de las tablas

- **clientes:** almacena la información de los clientes, como nombre, teléfono y correo electrónico.
- **empleados:** contiene los datos de los empleados y el puesto que desempeñan.
- **productos:** almacena los productos disponibles en la cafetería, incluyendo su nombre, precio y categoría.
- **pedidos:** registra los pedidos realizados, relacionando al cliente que los solicita y al empleado que los atiende.
- **detalle_pedido:** almacena los productos incluidos en cada pedido, su cantidad y precio unitario.

### 2.2 Relaciones entre las tablas

| Relación | Cardinalidad | Descripción |
|---|---|---|
| clientes → pedidos | 1:N | Un cliente puede realizar varios pedidos. |
| empleados → pedidos | 1:N | Un empleado puede atender varios pedidos. |
| pedidos → detalle_pedido | 1:N | Un pedido puede contener varios productos. |
| productos → detalle_pedido | 1:N | Un producto puede aparecer en diferentes pedidos. |

### 2.3 Definición de tipos de datos

A continuación, se muestran los campos y tipos de datos utilizados en cada tabla.

#### Tabla: clientes

| Campo | Tipo de dato | Descripción |
|---|---|---|
| id_cliente | INT | Identificador único del cliente (PK). |
| nombre | VARCHAR(100) | Nombre del cliente. |
| telefono | VARCHAR(15) | Número telefónico. |
| correo | VARCHAR(100) | Correo electrónico. |

#### Tabla: empleados

| Campo | Tipo de dato | Descripción |
|---|---|---|
| id_empleado | INT | Identificador único del empleado (PK). |
| nombre | VARCHAR(100) | Nombre del empleado. |
| puesto | VARCHAR(50) | Puesto que desempeña. |

#### Tabla: productos

| Campo | Tipo de dato | Descripción |
|---|---|---|
| id_producto | INT | Identificador único del producto (PK). |
| nombre | VARCHAR(100) | Nombre del producto. |
| precio | DECIMAL(10,2) | Precio del producto. |
| categoria | VARCHAR(50) | Categoría a la que pertenece. |

#### Tabla: pedidos

| Campo | Tipo de dato | Descripción |
|---|---|---|
| id_pedido | INT | Identificador único del pedido (PK). |
| id_cliente | INT | Identificador del cliente (FK). |
| id_empleado | INT | Identificador del empleado (FK). |
| fecha | DATETIME | Fecha y hora en que se realizó el pedido. |

#### Tabla: detalle_pedido

| Campo | Tipo de dato | Descripción |
|---|---|---|
| id_detalle | INT | Identificador único del detalle (PK). |
| id_pedido | INT | Identificador del pedido (FK). |
| id_producto | INT | Identificador del producto (FK). |
| cantidad | INT | Cantidad de productos solicitados. |
| precio_unitario | DECIMAL(10,2) | Precio de cada unidad del producto. |

## 3. Consultas SQL

Las siguientes consultas se encuentran en el archivo `data/03_consultas.sql`. Se pueden ejecutar directamente en phpMyAdmin o en cualquier cliente compatible con MySQL.

Las primeras cuatro consultas son básicas, mientras que las consultas restantes utilizan relaciones entre tablas, funciones de agregación y agrupaciones.

### 3.1 Mostrar todos los clientes

```sql
SELECT * FROM clientes;
```

Devuelve todos los registros y columnas de la tabla `clientes`.

### 3.2 Mostrar todos los productos

```sql
SELECT * FROM productos;
```

Muestra el catálogo completo de productos, incluyendo sus precios y categorías.

### 3.3 Consultar productos de una categoría

```sql
SELECT nombre, precio, categoria
FROM productos
WHERE categoria = 'Bebidas';
```

Utiliza `WHERE` para filtrar y mostrar únicamente los productos pertenecientes a la categoría Bebidas.

### 3.4 Mostrar productos ordenados por precio

```sql
SELECT nombre, precio
FROM productos
ORDER BY precio DESC;
```

Ordena los productos del precio más alto al más bajo mediante `ORDER BY DESC`.

### 3.5 Consultar los pedidos con el nombre del cliente

```sql
SELECT p.id_pedido, c.nombre AS cliente, p.fecha
FROM pedidos p
INNER JOIN clientes c ON p.id_cliente = c.id_cliente;
```

Relaciona las tablas `pedidos` y `clientes` mediante `INNER JOIN`, permitiendo mostrar el nombre del cliente en lugar de únicamente su identificador.

### 3.6 Mostrar los pedidos con el empleado que los atendió

```sql
SELECT p.id_pedido, c.nombre AS cliente, e.nombre AS empleado, p.fecha
FROM pedidos p
INNER JOIN clientes c ON p.id_cliente = c.id_cliente
INNER JOIN empleados e ON p.id_empleado = e.id_empleado;
```

Relaciona tres tablas para identificar qué cliente realizó cada pedido y qué empleado fue responsable de atenderlo.

### 3.7 Calcular el total de cada pedido

```sql
SELECT dp.id_pedido,
       SUM(dp.cantidad * dp.precio_unitario) AS total_pedido
FROM detalle_pedido dp
GROUP BY dp.id_pedido;
```

Multiplica la cantidad por el precio unitario de cada producto y suma los resultados para obtener el total de cada pedido mediante `SUM` y `GROUP BY`.

### 3.8 Mostrar el detalle completo de los pedidos

```sql
SELECT p.id_pedido, c.nombre AS cliente, pr.nombre AS producto,
       dp.cantidad, dp.precio_unitario,
       (dp.cantidad * dp.precio_unitario) AS subtotal
FROM detalle_pedido dp
INNER JOIN pedidos p ON dp.id_pedido = p.id_pedido
INNER JOIN clientes c ON p.id_cliente = c.id_cliente
INNER JOIN productos pr ON dp.id_producto = pr.id_producto;
```

Combina cuatro tablas para mostrar qué cliente solicitó cada producto, la cantidad, el precio unitario y el subtotal correspondiente. Funciona como un detalle de los pedidos realizados.

### 3.9 Consultar cuántos pedidos ha realizado cada cliente

```sql
SELECT c.id_cliente, c.nombre, COUNT(p.id_pedido) AS total_pedidos
FROM clientes c
LEFT JOIN pedidos p ON c.id_cliente = p.id_cliente
GROUP BY c.id_cliente, c.nombre;
```

Utiliza `LEFT JOIN` para incluir a todos los clientes, incluso aquellos que no han realizado pedidos. La función `COUNT` permite contar los pedidos de cada cliente.

### 3.10 Mostrar los productos que nunca se han vendido

```sql
SELECT pr.id_producto, pr.nombre, pr.precio
FROM productos pr
LEFT JOIN detalle_pedido dp ON pr.id_producto = dp.id_producto
WHERE dp.id_producto IS NULL;
```

Utiliza `LEFT JOIN` junto con `WHERE IS NULL` para identificar los productos que no aparecen en ningún detalle de pedido. Con los datos de prueba actuales, todos los productos se han vendido, por lo que el resultado es vacío.

## 4. Consultas de la API

El sistema incluye diez consultas disponibles mediante la ruta `/consultas`. Estas permiten obtener información útil para la administración y el análisis de las operaciones de la cafetería.

| N.º | Método y endpoint | Descripción |
|---|---|---|
| 1 | `GET /consultas/productos-mas-vendidos` | Muestra los cinco productos más vendidos. |
| 2 | `GET /consultas/ventas-por-dia` | Consulta las ventas totales por día. |
| 3 | `GET /consultas/mejores-clientes` | Muestra los cinco clientes que más gastan. |
| 4 | `GET /consultas/ventas-por-empleado` | Consulta el desempeño de cada empleado. |
| 5 | `GET /consultas/ingresos-por-categoria` | Muestra los ingresos por categoría de producto. |
| 6 | `GET /consultas/ticket/{id_pedido}` | Obtiene el ticket completo de un pedido. |
| 7 | `GET /consultas/clientes-sin-pedidos` | Consulta los clientes que nunca han comprado. |
| 8 | `GET /consultas/pedidos-sobre-promedio` | Muestra los pedidos cuyo total supera el promedio. |
| 9 | `GET /consultas/productos-sin-ventas` | Consulta los productos que nunca se han vendido. |
| 10 | `GET /consultas/ventas-por-mes` | Muestra las ventas agrupadas por mes. |

## 5. Ejecución del proyecto

Para ejecutar el proyecto es necesario tener instalado Docker Desktop y Git.

### 5.1 Clonar el repositorio

```bash
git clone https://github.com/candyJatz/sistema-cafeteria.git
cd sistema-cafeteria
```

### 5.2 Construir e iniciar los contenedores

```bash
docker compose up -d --build
```

### 5.3 Verificar que los contenedores estén funcionando

```bash
docker compose ps
```

### 5.4 Servicios disponibles

| Servicio | URL | Descripción |
|---|---|---|
| API (FastAPI) | http://localhost:8001 | Acceso a la API REST. |
| Swagger | http://localhost:8001/docs | Documentación interactiva para probar los endpoints. |
| phpMyAdmin | http://localhost:8180 | Administración de la base de datos MySQL. |

## 6. Reiniciar la base de datos desde cero

Si se modifican los scripts de inicialización ubicados en la carpeta `init/`, es necesario eliminar los contenedores y el volumen de la base de datos para que los scripts se ejecuten nuevamente.

**Importante:** el comando `docker compose down -v` elimina los volúmenes asociados al proyecto, por lo que se perderán los datos almacenados en ellos.

```bash
docker compose down -v
docker compose up -d --build
```

## 7. Conclusión

El desarrollo de este proyecto permitió integrar una base de datos relacional con una API para administrar las operaciones de una cafetería. Mediante MySQL se organizaron los datos en tablas relacionadas, mientras que FastAPI permitió realizar operaciones y consultas sobre la información almacenada.

Además, el uso de Docker facilitó la ejecución de los diferentes servicios y la organización del entorno de desarrollo. Las consultas SQL y los endpoints implementados permiten obtener información útil para el seguimiento de pedidos, productos, clientes y ventas.
