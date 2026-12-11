from typing import Any

from fastapi import APIRouter, HTTPException, status

from app.api.dependencies import ServiceDep
from app.api.schemas.shipment import ShipmentCreate, ShipmentRead, ShipmentUpdate
from app.database.models import Shipment

router = APIRouter(prefix="/shipments", tags=["Shipment"])


@router.post("/")
async def submit_shipment(
    shipment: ShipmentCreate,
    service: ServiceDep,
) -> Shipment:
    return await service.add(shipment)


@router.get("/{id}", response_model=ShipmentRead)
async def get_shipment(id: int, service: ServiceDep):
    shipment = await service.get(id)

    if shipment is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail=f"Given id {id} doesn't exist"
        )
    return shipment


@router.patch("/{id}", response_model=ShipmentRead)
async def update_shipment(
    id: int, shipment_update: ShipmentUpdate, service: ServiceDep
):
    update = shipment_update.model_dump(exclude_none=True)

    if not update:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="No data provided to update"
        )

    shipment = await service.update(id, shipment_update)

    return shipment


@router.delete("/{id}")
async def delete_shipment(id: int, service: ServiceDep) -> dict[str, Any]:
    await service.delete(id)

    return {
        "message": "shipment deleted successfully",
    }
