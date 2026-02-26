from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/api/tools")

class VentaRequest(BaseModel):
    producto: str
    cantidad: float
    precio: float

@router.post("/registrar_venta")
async def registrar_venta(venta: VentaRequest):
    # Fictitious simulation of registering a sale
    # In a real app, this would hit a database
    return {
        "status": "success",
        "message": f"Venta registrada exitosamente: {venta.cantidad} de {venta.producto} a {venta.precio}.",
        "data": {
            "producto": venta.producto,
            "cantidad": venta.cantidad,
            "precio": venta.precio,
            "total": venta.cantidad * venta.precio
        }
    }
