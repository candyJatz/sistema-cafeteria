from fastapi import APIRouter, HTTPException

from app import models
from app.schemas import PedidoCreate


router = APIRouter(
    prefix="/pedidos",
    tags=["Pedidos"]
)


@router.get("/")
def listar_pedidos():
    return models.obtener_pedidos()


@router.get("/{id_pedido}")
def consultar_pedido(id_pedido: int):
    pedido = models.obtener_pedido(id_pedido)

    if pedido is None:
        raise HTTPException(status_code=404, detail="Pedido no encontrado")

    return pedido


@router.post("/", status_code=201)
def registrar_pedido(pedido: PedidoCreate):
    detalles = [d.model_dump() for d in pedido.detalles]

    try:
        id_pedido, total = models.crear_pedido(
            pedido.id_cliente, pedido.id_empleado, detalles
        )
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    return {
        "mensaje": "Pedido registrado correctamente",
        "id_pedido": id_pedido,
        "total": total
    }


@router.delete("/{id_pedido}")
def borrar_pedido(id_pedido: int):
    resultado = models.eliminar_pedido(id_pedido)

    if resultado == 0:
        raise HTTPException(status_code=404, detail="Pedido no encontrado")

    return {"mensaje": "Pedido eliminado correctamente"}
