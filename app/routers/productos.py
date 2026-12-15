from fastapi import APIRouter, HTTPException

from app import models
from app.models import ConflictError
from app.schemas import ProductoCreate, ProductoUpdate


router = APIRouter(
    prefix="/productos",
    tags=["Productos"]
)


# ============================================
# GET: Obtener todos los productos
# ============================================

@router.get("/")
def listar_productos():
    return models.obtener_productos()


# ============================================
# GET: Obtener un producto por ID
# ============================================

@router.get("/{id_producto}")
def consultar_producto(id_producto: int):
    producto = models.obtener_producto(id_producto)

    if producto is None:
        raise HTTPException(
            status_code=404,
            detail="Producto no encontrado"
        )

    return producto


# ============================================
# POST: Registrar un producto
# ============================================

@router.post("/", status_code=201)
def registrar_producto(producto: ProductoCreate):
    id_producto = models.crear_producto(
        producto.nombre,
        producto.precio,
        producto.categoria
    )

    return {
        "mensaje": "Producto registrado correctamente",
        "id_producto": id_producto
    }


# ============================================
# PUT: Actualizar un producto
# ============================================

@router.put("/{id_producto}")
def modificar_producto(id_producto: int, producto: ProductoUpdate):
    resultado = models.actualizar_producto(
        id_producto,
        producto.nombre,
        producto.precio,
        producto.categoria
    )

    if resultado == 0:
        raise HTTPException(
            status_code=404,
            detail="Producto no encontrado o sin cambios"
        )

    return {
        "mensaje": "Producto actualizado correctamente"
    }


# ============================================
# DELETE: Eliminar un producto
# ============================================

@router.delete("/{id_producto}")
def borrar_producto(id_producto: int):
    try:
        resultado = models.eliminar_producto(id_producto)
    except ConflictError as error:
        raise HTTPException(status_code=409, detail=str(error))

    if resultado == 0:
        raise HTTPException(
            status_code=404,
            detail="Producto no encontrado"
        )

    return {
        "mensaje": "Producto eliminado correctamente"
    }
