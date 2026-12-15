from fastapi import APIRouter, HTTPException

from app import models
from app.models import ConflictError
from app.schemas import ClienteCreate, ClienteUpdate


router = APIRouter(
    prefix="/clientes",
    tags=["Clientes"]
)


# ============================================
# GET: Obtener todos los clientes
# ============================================

@router.get("/")
def listar_clientes():
    return models.obtener_clientes()


# ============================================
# GET: Obtener un cliente por ID
# ============================================

@router.get("/{id_cliente}")
def consultar_cliente(id_cliente: int):
    cliente = models.obtener_cliente(id_cliente)

    if cliente is None:
        raise HTTPException(
            status_code=404,
            detail="Cliente no encontrado"
        )

    return cliente


# ============================================
# POST: Registrar un cliente
# ============================================

@router.post("/", status_code=201)
def registrar_cliente(cliente: ClienteCreate):
    try:
        id_cliente = models.crear_cliente(
            cliente.nombre,
            cliente.telefono,
            cliente.correo
        )
    except ConflictError as error:
        raise HTTPException(status_code=409, detail=str(error))

    return {
        "mensaje": "Cliente registrado correctamente",
        "id_cliente": id_cliente
    }


# ============================================
# PUT: Actualizar un cliente
# ============================================

@router.put("/{id_cliente}")
def modificar_cliente(id_cliente: int, cliente: ClienteUpdate):
    try:
        resultado = models.actualizar_cliente(
            id_cliente,
            cliente.nombre,
            cliente.telefono,
            cliente.correo
        )
    except ConflictError as error:
        raise HTTPException(status_code=409, detail=str(error))

    if resultado == 0:
        raise HTTPException(
            status_code=404,
            detail="Cliente no encontrado o sin cambios"
        )

    return {
        "mensaje": "Cliente actualizado correctamente"
    }


# ============================================
# DELETE: Eliminar un cliente
# ============================================

@router.delete("/{id_cliente}")
def borrar_cliente(id_cliente: int):
    resultado = models.eliminar_cliente(id_cliente)

    if resultado == 0:
        raise HTTPException(
            status_code=404,
            detail="Cliente no encontrado"
        )

    return {
        "mensaje": "Cliente eliminado correctamente"
    }
