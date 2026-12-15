from fastapi import APIRouter, HTTPException

from app import models
from app.schemas import EmpleadoCreate, EmpleadoUpdate


router = APIRouter(
    prefix="/empleados",
    tags=["Empleados"]
)


@router.get("/")
def listar_empleados():
    return models.obtener_empleados()


@router.get("/{id_empleado}")
def consultar_empleado(id_empleado: int):
    empleado = models.obtener_empleado(id_empleado)

    if empleado is None:
        raise HTTPException(
            status_code=404,
            detail="Empleado no encontrado"
        )

    return empleado


@router.post("/", status_code=201)
def registrar_empleado(empleado: EmpleadoCreate):
    id_empleado = models.crear_empleado(
        empleado.nombre,
        empleado.puesto,
        empleado.telefono
    )

    return {
        "mensaje": "Empleado registrado correctamente",
        "id_empleado": id_empleado
    }


@router.put("/{id_empleado}")
def modificar_empleado(id_empleado: int, empleado: EmpleadoUpdate):
    resultado = models.actualizar_empleado(
        id_empleado,
        empleado.nombre,
        empleado.puesto,
        empleado.telefono
    )

    if resultado == 0:
        raise HTTPException(
            status_code=404,
            detail="Empleado no encontrado o sin cambios"
        )

    return {
        "mensaje": "Empleado actualizado correctamente"
    }


@router.delete("/{id_empleado}")
def borrar_empleado(id_empleado: int):
    resultado = models.eliminar_empleado(id_empleado)

    if resultado == 0:
        raise HTTPException(
            status_code=404,
            detail="Empleado no encontrado"
        )

    return {
        "mensaje": "Empleado eliminado correctamente"
    }
