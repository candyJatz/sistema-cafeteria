
-- ============================================
-- PROYECTO: SISTEMA DE GESTION DE CAFETERIA
-- ARCHIVO: 02_datos_prueba.sql
-- DESCRIPCION: Insercion de datos de prueba
-- ============================================

USE cafeteria;

-- ============================================
-- 1. CLIENTES
-- ============================================

INSERT INTO clientes (nombre, telefono, correo)
VALUES
('Juan Perez', '9531234567', 'juan@gmail.com'),
('Maria Lopez', '9537654321', 'maria@gmail.com'),
('Pedro Garcia', '9535551234', 'pedro@gmail.com'),
('Laura Hernandez', '9534443322', 'laura@gmail.com'),
('Carlos Mendoza', '9532221100', 'carlos@gmail.com');

-- ============================================
-- 2. EMPLEADOS
-- ============================================

INSERT INTO empleados (nombre, puesto)
VALUES
('Ana Torres', 'Cajera'),
('Carlos Ruiz', 'Barista'),
('Sofia Martinez', 'Encargada');

-- ============================================
-- 3. PRODUCTOS
-- ============================================

INSERT INTO productos (nombre, precio, categoria)
VALUES
('Cafe americano', 35.00, 'Bebidas'),
('Capuchino', 45.00, 'Bebidas'),
('Latte', 50.00, 'Bebidas'),
('Sandwich', 55.00, 'Alimentos'),
('Pastel de chocolate', 60.00, 'Postres'),
('Te verde', 30.00, 'Bebidas'),
('Galletas', 20.00, 'Postres'),
('Croissant', 38.00, 'Alimentos');

-- ============================================
-- 4. PEDIDOS
-- ============================================

INSERT INTO pedidos (id_cliente, id_empleado, fecha)
VALUES
(1, 1, '2026-12-10 09:30:00'),
(2, 2, '2026-12-10 10:15:00'),
(3, 1, '2026-12-10 11:00:00'),
(1, 3, '2026-12-11 12:30:00'),
(4, 2, '2026-12-11 13:15:00'),
(5, 1, '2026-12-12 08:45:00'),
(2, 3, '2026-12-12 09:20:00');

-- ============================================
-- 5. DETALLE DE PEDIDOS
-- ============================================

INSERT INTO detalle_pedido
(id_pedido, id_producto, cantidad, precio_unitario)
VALUES
(1, 1, 2, 35.00),
(1, 4, 1, 55.00),

(2, 2, 1, 45.00),
(2, 5, 2, 60.00),

(3, 3, 2, 50.00),
(3, 7, 3, 20.00),

(4, 2, 2, 45.00),
(4, 8, 1, 38.00),

(5, 1, 1, 35.00),
(5, 6, 2, 30.00),

(6, 4, 2, 55.00),
(6, 5, 1, 60.00),

(7, 3, 1, 50.00),
(7, 7, 2, 20.00);
