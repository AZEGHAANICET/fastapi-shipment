from http.client import HTTPException

from fastapi import APIRouter
from starlette import status
from api.schemas.shipment import ShipmentRead, ShipmentCreate, ShipmentUpdate

router = APIRouter()



### Shipments datastore as dict
shipments = {
    12701: {"weight": 8.2, "content": "aluminum sheets", "status": "placed", "destination": 11002},
    12702: {"weight": 14.7, "content": "steel rods", "status": "shipped", "destination": 11003},
    12703: {"weight": 11.4, "content": "copper wires", "status": "delivered", "destination": 11002},
    12704: {"weight": 17.8, "content": "iron plates", "status": "in transit", "destination": 11005},
    12705: {"weight": 10.3, "content": "brass fittings", "status": "returned", "destination": 11008},
}


###  a shipment by id
@router.get("/shipment", response_model=ShipmentRead)
def get_shipment(id: int):
    # Check for shipment with given id
    if id not in shipments:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Given id doesn't exist!",
        )

    return shipments[id]


### Create a new shipment with content and weight
@router.post("/shipment", response_model=None)
def submit_shipment(shipment: ShipmentCreate) -> dict[str, int]:
    # Create and assign shipment a new id
    new_id = max(shipments.keys()) + 1
    # Add to shipments dict
    shipments[new_id] = {
        **shipment.model_dump(),
        "status": "placed",
    }
    # Return id for later use
    return {"id": new_id}


### Update fields of a shipment
@router.patch("/shipment", response_model=ShipmentRead)
def update_shipment(id: int, body: ShipmentUpdate):
    # Update data with given fields
    shipments[id].update(body.model_dump(exclude_none=True))
    return shipments[id]


### Delete a shipment by id
@router.delete("/shipment")
def delete_shipment(id: int) -> dict[str, str]:
    # Remove from datastore
    shipments.pop(id)

    return {"detail": f"Shipment with id #{id} is deleted!"}


