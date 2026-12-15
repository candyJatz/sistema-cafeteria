
from pydantic import BaseModel, Field, field_validator
from typing import Optional


# ============================================
# ESQUEMA DE CLIENTES
# ============================================

class ClienteCreate(BaseModel):
    nombre: str = Field(..., min_length=2, max_length=100)
    telefono: Optional[str] = Field(default=None, max_length=15)
    correo: Optional[str] = Field(default=None, max_length=100)

    # corrige las mayusculas del nombre
    @field_validator("nombre")
    @classmethod
    def nombre_mayusculas(cls, nombre):
        return nombre.strip().title()

    # el correo siempre en minusculas
    @field_validator("correo")
    @classmethod
    def correo_minusculas(cls, correo):
        if correo:
            return correo.strip().lower()
        return correo


class ClienteUpdate(BaseModel):
    nombre: str = Field(..., min_length=2, max_length=100)
    telefono: Optional[str] = Field(default=None, max_length=15)
    correo: Optional[str] = Field(default=None, max_length=100)

    # corrige las mayusculas del nombre
    @field_validator("nombre")
    @classmethod
    def nombre_mayusculas(cls, nombre):
        return nombre.strip().title()

    # el correo siempre en minusculas
    @field_validator("correo")
    @classmethod
    def correo_minusculas(cls, correo):
        if correo:
            return correo.strip().lower()
        return correo


# ============================================
# ESQUEMA DE PRODUCTOS
# ============================================

class ProductoCreate(BaseModel):
    nombre: str = Field(..., min_length=2, max_length=100)
    precio: float = Field(..., ge=0)
    categoria: str = Field(..., min_length=2, max_length=50)


class ProductoUpdate(BaseModel):
    nombre: str = Field(..., min_length=2, max_length=100)
    precio: float = Field(..., ge=0)
    categoria: str = Field(..., min_length=2, max_length=50)


# ============================================
# ESQUEMA DE PEDIDOS
# ============================================

class DetallePedidoCreate(BaseModel):
    id_producto: int = Field(..., gt=0)
    cantidad: int = Field(..., gt=0)


class PedidoCreate(BaseModel):
    id_cliente: int = Field(..., gt=0)
    id_empleado: int = Field(..., gt=0)
    detalles: list[DetallePedidoCreate] = Field(..., min_length=1)


# ============================================
# ESQUEMA DE EMPLEADOS
# ============================================

class EmpleadoCreate(BaseModel):
    nombre: str = Field(..., min_length=2, max_length=100)
    puesto: str = Field(..., min_length=2, max_length=50)
    telefono: Optional[str] = Field(default=None, max_length=15)


class EmpleadoUpdate(BaseModel):
    nombre: str = Field(..., min_length=2, max_length=100)
    puesto: str = Field(..., min_length=2, max_length=50)
    telefono: Optional[str] = Field(default=None, max_length=15)
