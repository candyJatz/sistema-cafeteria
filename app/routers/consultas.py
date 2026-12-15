from typing import Optional

from fastapi import APIRouter, HTTPException, Query

from app.database import get_connection


router = APIRouter(
    prefix="/consultas",
    tags=["Consultas clave"]
)


def ejecutar(sql, params=()):

    conexion = get_connection()

    try:
        with conexion.cursor() as cursor:
            cursor.execute(sql, params)
            return cursor.fetchall()
    finally:
        conexion.close()


# 1. Top 5 productos más vendidos
@router.get("/productos-mas-vendidos")
def productos_mas_vendidos():
    return ejecutar("""
        SELECT p.id_producto, p.nombre,
               SUM(d.cantidad) AS unidades_vendidas,
               SUM(d.cantidad * d.precio_unitario) AS ingresos
        FROM detalle_pedido d
        JOIN productos p ON p.id_producto = d.id_producto
        GROUP BY p.id_producto, p.nombre
        ORDER BY unidades_vendidas DESC
        LIMIT 5
    """)


# 2. Ventas totales por día
@router.get("/ventas-por-dia")
def ventas_por_dia(
    anio: Optional[int] = Query(
        None, ge=1000, le=9999,
        description="Año de 4 dígitos (ej. 2026)"
    )
):
    # si mandan año, se filtra por ese año
    filtro = ""
    params = ()
    if anio is not None:
        filtro = "WHERE YEAR(p.fecha) = %s"
        params = (anio,)

    return ejecutar(f"""
        SELECT DATE(p.fecha) AS dia,
               COUNT(DISTINCT p.id_pedido) AS num_pedidos,
               SUM(d.cantidad * d.precio_unitario) AS venta_total
        FROM pedidos p
        JOIN detalle_pedido d ON d.id_pedido = p.id_pedido
        {filtro}
        GROUP BY DATE(p.fecha)
        ORDER BY dia DESC
    """, params)


# 3. Mejores clientes
@router.get("/mejores-clientes")
def mejores_clientes():
    return ejecutar("""
        SELECT c.id_cliente, c.nombre,
               COUNT(DISTINCT p.id_pedido) AS num_pedidos,
               SUM(d.cantidad * d.precio_unitario) AS total_gastado
        FROM clientes c
        JOIN pedidos p ON p.id_cliente = c.id_cliente
        JOIN detalle_pedido d ON d.id_pedido = p.id_pedido
        GROUP BY c.id_cliente, c.nombre
        ORDER BY total_gastado DESC
        LIMIT 5
    """)


# 4. Ventas por empleado
@router.get("/ventas-por-empleado")
def ventas_por_empleado():
    return ejecutar("""
        SELECT e.id_empleado, e.nombre, e.puesto,
               COUNT(DISTINCT p.id_pedido) AS pedidos_atendidos,
               COALESCE(
                   SUM(d.cantidad * d.precio_unitario), 0
               ) AS total_vendido
        FROM empleados e
        LEFT JOIN pedidos p ON p.id_empleado = e.id_empleado
        LEFT JOIN detalle_pedido d ON d.id_pedido = p.id_pedido
        GROUP BY e.id_empleado, e.nombre, e.puesto
        ORDER BY total_vendido DESC
    """)


# 5. Ingresos por categoría
@router.get("/ingresos-por-categoria")
def ingresos_por_categoria():
    return ejecutar("""
        SELECT pr.categoria,
               SUM(d.cantidad) AS unidades,
               SUM(d.cantidad * d.precio_unitario) AS ingresos
        FROM detalle_pedido d
        JOIN productos pr ON pr.id_producto = d.id_producto
        GROUP BY pr.categoria
        ORDER BY ingresos DESC
    """)


# 6. Ticket completo de un pedido
@router.get("/ticket/{id_pedido}")
def ticket_pedido(id_pedido: int):
    # validacion del ticket: el id tiene que ser mayor que 0
    if id_pedido <= 0:
        raise HTTPException(status_code=400, detail="El id debe ser mayor que 0")

    ticket = ejecutar("""
        SELECT p.id_pedido, p.fecha,
               c.nombre AS cliente,
               e.nombre AS atendio,
               pr.nombre AS producto,
               d.cantidad,
               d.precio_unitario,
               (d.cantidad * d.precio_unitario) AS subtotal
        FROM pedidos p
        JOIN clientes c ON c.id_cliente = p.id_cliente
        JOIN empleados e ON e.id_empleado = p.id_empleado
        JOIN detalle_pedido d ON d.id_pedido = p.id_pedido
        JOIN productos pr ON pr.id_producto = d.id_producto
        WHERE p.id_pedido = %s
    """, (id_pedido,))

    # si no hay pedido, error 404
    if not ticket:
        raise HTTPException(status_code=404, detail="Pedido no encontrado")

    return ticket


# 7. Clientes sin pedidos
@router.get("/clientes-sin-pedidos")
def clientes_sin_pedidos():
    return ejecutar("""
        SELECT c.id_cliente, c.nombre
        FROM clientes c
        LEFT JOIN pedidos p ON p.id_cliente = c.id_cliente
        WHERE p.id_pedido IS NULL
    """)


# 8. Pedidos arriba del promedio
@router.get("/pedidos-sobre-promedio")
def pedidos_sobre_promedio():
    return ejecutar("""
        SELECT p.id_pedido, p.fecha,
               SUM(d.cantidad * d.precio_unitario) AS total
        FROM pedidos p
        JOIN detalle_pedido d ON d.id_pedido = p.id_pedido
        GROUP BY p.id_pedido, p.fecha
        HAVING total > (
            SELECT AVG(total_pedido)
            FROM (
                SELECT SUM(cantidad * precio_unitario) AS total_pedido
                FROM detalle_pedido
                GROUP BY id_pedido
            ) AS promedios
        )
        ORDER BY total DESC
    """)


# 9. Productos nunca vendidos
@router.get("/productos-sin-ventas")
def productos_sin_ventas():
    return ejecutar("""
        SELECT pr.id_producto, pr.nombre, pr.categoria
        FROM productos pr
        LEFT JOIN detalle_pedido d ON d.id_producto = pr.id_producto
        WHERE d.id_detalle IS NULL
    """)


# 10. Ventas por mes
@router.get("/ventas-por-mes")
def ventas_por_mes(
    anio: Optional[int] = Query(
        None, ge=1000, le=9999,
        description="Año de 4 dígitos (ej. 2026)"
    )
):
    # si mandan año, se filtra por ese año
    filtro = ""
    params = ()
    if anio is not None:
        filtro = "WHERE YEAR(p.fecha) = %s"
        params = (anio,)

    return ejecutar(f"""
        SELECT DATE_FORMAT(p.fecha, '%%Y-%%m') AS mes,
               COUNT(DISTINCT p.id_pedido) AS num_pedidos,
               SUM(d.cantidad * d.precio_unitario) AS venta_total
        FROM pedidos p
        JOIN detalle_pedido d ON d.id_pedido = p.id_pedido
        {filtro}
        GROUP BY DATE_FORMAT(p.fecha, '%%Y-%%m')
        ORDER BY mes
    """, params)
