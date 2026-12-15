from typing import cast

from app.database import get_connection


class ConflictError(Exception):
    pass


# ============================================
# MODELO DE CLIENTES
# ============================================

def obtener_clientes():
    conexion = get_connection()
    try:
        with conexion.cursor() as cursor:
            cursor.execute("SELECT * FROM clientes")
            return cursor.fetchall()
    finally:
        conexion.close()


def obtener_cliente(id_cliente):
    conexion = get_connection()
    try:
        with conexion.cursor() as cursor:
            cursor.execute(
                "SELECT * FROM clientes WHERE id_cliente = %s",
                (id_cliente,)
            )
            return cursor.fetchone()
    finally:
        conexion.close()


def crear_cliente(nombre, telefono, correo):
    conexion = get_connection()
    try:
        with conexion.cursor() as cursor:
            if correo is not None:
                cursor.execute(
                    "SELECT id_cliente FROM clientes WHERE correo = %s LIMIT 1",
                    (correo,)
                )
                if cursor.fetchone() is not None:
                    raise ConflictError("Ya existe un cliente con ese correo")

            if telefono is not None:
                cursor.execute(
                    "SELECT id_cliente FROM clientes WHERE telefono = %s LIMIT 1",
                    (telefono,)
                )
                if cursor.fetchone() is not None:
                    raise ConflictError("Ya existe un cliente con ese teléfono")

            cursor.execute("""
                INSERT INTO clientes (nombre, telefono, correo)
                VALUES (%s, %s, %s)
            """, (nombre, telefono, correo))
            conexion.commit()
            return cursor.lastrowid
    finally:
        conexion.close()


def actualizar_cliente(id_cliente, nombre, telefono, correo):
    conexion = get_connection()
    try:
        with conexion.cursor() as cursor:
            if correo is not None:
                cursor.execute(
                    "SELECT id_cliente FROM clientes WHERE correo = %s AND id_cliente <> %s LIMIT 1",
                    (correo, id_cliente)
                )
                if cursor.fetchone() is not None:
                    raise ConflictError("Ya existe otro cliente con ese correo")

            if telefono is not None:
                cursor.execute(
                    "SELECT id_cliente FROM clientes WHERE telefono = %s AND id_cliente <> %s LIMIT 1",
                    (telefono, id_cliente)
                )
                if cursor.fetchone() is not None:
                    raise ConflictError("Ya existe otro cliente con ese teléfono")

            cursor.execute("""
                UPDATE clientes
                SET nombre = %s, telefono = %s, correo = %s
                WHERE id_cliente = %s
            """, (nombre, telefono, correo, id_cliente))
            conexion.commit()
            return cursor.rowcount
    finally:
        conexion.close()


def eliminar_cliente(id_cliente):
    conexion = get_connection()
    try:
        with conexion.cursor() as cursor:
            cursor.execute(
                "DELETE FROM clientes WHERE id_cliente = %s",
                (id_cliente,)
            )
            conexion.commit()
            return cursor.rowcount
    finally:
        conexion.close()


# ============================================
# MODELO DE PRODUCTOS
# ============================================

def obtener_productos():
    conexion = get_connection()
    try:
        with conexion.cursor() as cursor:
            cursor.execute("SELECT * FROM productos")
            return cursor.fetchall()
    finally:
        conexion.close()


def obtener_producto(id_producto):
    conexion = get_connection()
    try:
        with conexion.cursor() as cursor:
            cursor.execute(
                "SELECT * FROM productos WHERE id_producto = %s",
                (id_producto,)
            )
            return cursor.fetchone()
    finally:
        conexion.close()


def crear_producto(nombre, precio, categoria):
    conexion = get_connection()
    try:
        with conexion.cursor() as cursor:
            cursor.execute("""
                INSERT INTO productos (nombre, precio, categoria)
                VALUES (%s, %s, %s)
            """, (nombre, precio, categoria))
            conexion.commit()
            return cursor.lastrowid
    finally:
        conexion.close()


def actualizar_producto(id_producto, nombre, precio, categoria):
    conexion = get_connection()
    try:
        with conexion.cursor() as cursor:
            cursor.execute("""
                UPDATE productos
                SET nombre = %s, precio = %s, categoria = %s
                WHERE id_producto = %s
            """, (nombre, precio, categoria, id_producto))
            conexion.commit()
            return cursor.rowcount
    finally:
        conexion.close()


def eliminar_producto(id_producto):
    conexion = get_connection()
    try:
        with conexion.cursor() as cursor:
            cursor.execute(
                "SELECT COUNT(*) AS total FROM detalle_pedido WHERE id_producto = %s",
                (id_producto,)
            )
            fila = cast(dict, cursor.fetchone())
            if fila and fila["total"] > 0:
                raise ConflictError(
                    "No se puede eliminar el producto porque tiene pedidos asociados"
                )

            cursor.execute(
                "DELETE FROM productos WHERE id_producto = %s",
                (id_producto,)
            )
            conexion.commit()
            return cursor.rowcount
    finally:
        conexion.close()


# ============================================
# MODELO DE EMPLEADOS
# ============================================

def obtener_empleados():
    conexion = get_connection()
    try:
        with conexion.cursor() as cursor:
            cursor.execute("SELECT * FROM empleados")
            return cursor.fetchall()
    finally:
        conexion.close()


def obtener_empleado(id_empleado):
    conexion = get_connection()
    try:
        with conexion.cursor() as cursor:
            cursor.execute(
                "SELECT * FROM empleados WHERE id_empleado = %s",
                (id_empleado,)
            )
            return cursor.fetchone()
    finally:
        conexion.close()


def crear_empleado(nombre, puesto, telefono=None):
    # La tabla empleados no tiene columna telefono.
    conexion = get_connection()
    try:
        with conexion.cursor() as cursor:
            cursor.execute("""
                INSERT INTO empleados (nombre, puesto)
                VALUES (%s, %s)
            """, (nombre, puesto))
            conexion.commit()
            return cursor.lastrowid
    finally:
        conexion.close()


def actualizar_empleado(
    id_empleado, nombre, puesto, telefono=None
):
    # La tabla empleados solamente almacena nombre y puesto.
    conexion = get_connection()
    try:
        with conexion.cursor() as cursor:
            cursor.execute("""
                UPDATE empleados
                SET nombre = %s, puesto = %s
                WHERE id_empleado = %s
            """, (nombre, puesto, id_empleado))
            conexion.commit()
            return cursor.rowcount
    finally:
        conexion.close()


def eliminar_empleado(id_empleado):
    conexion = get_connection()
    try:
        with conexion.cursor() as cursor:
            cursor.execute(
                "DELETE FROM empleados WHERE id_empleado = %s",
                (id_empleado,)
            )
            conexion.commit()
            return cursor.rowcount
    finally:
        conexion.close()


# ============================================
# MODELO DE PEDIDOS
# ============================================

def obtener_pedidos():
    conexion = get_connection()
    try:
        with conexion.cursor() as cursor:
            cursor.execute("""
                SELECT
                    p.id_pedido,
                    p.fecha,
                    c.nombre AS cliente,
                    e.nombre AS empleado,
                    COALESCE(
                        SUM(d.cantidad * d.precio_unitario), 0
                    ) AS total
                FROM pedidos p
                JOIN clientes c
                    ON c.id_cliente = p.id_cliente
                JOIN empleados e
                    ON e.id_empleado = p.id_empleado
                LEFT JOIN detalle_pedido d
                    ON d.id_pedido = p.id_pedido
                GROUP BY
                    p.id_pedido, p.fecha, c.nombre, e.nombre
                ORDER BY p.fecha DESC
            """)
            return cursor.fetchall()
    finally:
        conexion.close()


def obtener_pedido(id_pedido):
    conexion = get_connection()
    try:
        with conexion.cursor() as cursor:
            cursor.execute("""
                SELECT
                    p.id_pedido,
                    p.fecha,
                    c.nombre AS cliente,
                    e.nombre AS empleado,
                    COALESCE(
                        SUM(d.cantidad * d.precio_unitario), 0
                    ) AS total
                FROM pedidos p
                JOIN clientes c
                    ON c.id_cliente = p.id_cliente
                JOIN empleados e
                    ON e.id_empleado = p.id_empleado
                LEFT JOIN detalle_pedido d
                    ON d.id_pedido = p.id_pedido
                WHERE p.id_pedido = %s
                GROUP BY
                    p.id_pedido, p.fecha, c.nombre, e.nombre
            """, (id_pedido,))

            fila = cursor.fetchone()

            if fila is None:
                return None

            pedido = cast(dict, fila)

            cursor.execute("""
                SELECT
                    d.id_detalle,
                    pr.nombre AS producto,
                    d.cantidad,
                    d.precio_unitario,
                    (d.cantidad * d.precio_unitario) AS subtotal
                FROM detalle_pedido d
                JOIN productos pr
                    ON pr.id_producto = d.id_producto
                WHERE d.id_pedido = %s
            """, (id_pedido,))

            pedido["detalles"] = cursor.fetchall()
            return pedido
    finally:
        conexion.close()


def crear_pedido(id_cliente, id_empleado, detalles):
    conexion = get_connection()

    try:
        with conexion.cursor() as cursor:
            cursor.execute("""
                INSERT INTO pedidos (id_cliente, id_empleado)
                VALUES (%s, %s)
            """, (id_cliente, id_empleado))

            id_pedido = cursor.lastrowid
            total = 0

            for item in detalles:
                cursor.execute(
                    "SELECT precio FROM productos WHERE id_producto = %s",
                    (item["id_producto"],)
                )

                fila = cursor.fetchone()

                if fila is None:
                    raise ValueError(
                        f"Producto {item['id_producto']} no existe"
                    )

                producto = cast(dict, fila)
                precio = producto["precio"]

                cursor.execute("""
                    INSERT INTO detalle_pedido (
                        id_pedido,
                        id_producto,
                        cantidad,
                        precio_unitario
                    )
                    VALUES (%s, %s, %s, %s)
                """, (
                    id_pedido,
                    item["id_producto"],
                    item["cantidad"],
                    precio
                ))

                total += precio * item["cantidad"]

            conexion.commit()
            return id_pedido, total

    except Exception:
        conexion.rollback()
        raise

    finally:
        conexion.close()


def eliminar_pedido(id_pedido):
    conexion = get_connection()

    try:
        with conexion.cursor() as cursor:
            # Primero eliminar los detalles por la clave foránea.
            cursor.execute("""
                DELETE FROM detalle_pedido
                WHERE id_pedido = %s
            """, (id_pedido,))

            # Después eliminar el pedido.
            cursor.execute("""
                DELETE FROM pedidos
                WHERE id_pedido = %s
            """, (id_pedido,))

            conexion.commit()
            return cursor.rowcount

    except Exception:
        conexion.rollback()
        raise

    finally:
        conexion.close()
