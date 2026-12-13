
from fastapi import FastAPI

from app.routers import (
    clientes,
    consultas,
    empleados,
    pedidos,
    productos
)

app = FastAPI(
    title="API de Cafetería",
    description="API para administrar la base de datos de una cafetería",
    version="1.0.0"
)


app.include_router(clientes.router)
app.include_router(consultas.router)
app.include_router(empleados.router)
app.include_router(pedidos.router)
app.include_router(productos.router)


@app.get("/")
def inicio():
    return {
        "mensaje": "API de Cafetería funcionando correctamente >w<"
    }
