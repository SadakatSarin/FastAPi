from fastapi import FastAPI, HTTPException, status
from typing import Any
from .schemas import Shipment
from enum import Enum


app = FastAPI()

shipments = {
    12701: {"weight": 0.6, "content": "glassware", "status": "placed"},
    12702: {"weight": 2.3, "content": "books", "status": "shipped"},
    12703: {"weight": 1.1, "content": "electronics", "status": "delivered"},
    12704: {"weight": 3.5, "content": "furniture", "status": "in transit"},
    12705: {"weight": 0.9, "content": "clothing", "status": "returned"},
    12706: {"weight": 4.0, "content": "appliances", "status": "processing"},
    12707: {"weight": 1.8, "content": "toys", "status": "placed"},
}

@app.get("/shipment/{id}")
def get_shipment(id: int) -> dict[str, Any]:
    if id not in shipments:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Given id doesn't exist!"
        )
    return {"id": id, **shipments[id]}

@app.post("/shipment")
def submit_shipment(shipment: Shipment) -> dict[str, int]:
    # if shipment.weight > 25:
    #     raise HTTPException(
    #         status_code=status.HTTP_400_BAD_REQUEST,
    #         detail="maximum weight limit is 25 kg"
    #     )
    new_id = max(shipments.keys()) + 1
    shipments[new_id] = {
        "content": shipment.content,
        "weight": shipment.weight,
        "status": "placed",
    }
    return {"id": new_id}


class ShipmentStatus(str,Enum):
    placed="placed"
    in_transit="in_transit"
    out_for_delivery="out_for_delivery"
    delivered="delivered"

# The PATCH endpoint now accepts a dictionary and uses the .update() method.
# This allows for partial updates in a more flexible and Pythonic way.
@app.patch("/shipment/{id}")
def patch_shipment(id: int, body: dict[str, ShipmentStatus]) -> dict[str, Any]:
    if id not in shipments:
        raise HTTPException(
            status_code=404,
            detail="Shipment not found"
        )
    
    # Use the .update() method for a more concise way to merge the dictionaries
    shipments[id].update(body)
    
    return {"id": id, **shipments[id]}




@app.put("/shipment/{id}")
def update_shipment(id: int, content: str | None = None, weight: float | None = None, status: str | None = None) -> dict[str, Any]:
    if id not in shipments:
        raise HTTPException(
            status_code=404,
            detail="Shipment not found"
        )
    if content is not None:
        shipments[id]["content"] = content
    if weight is not None:
        shipments[id]["weight"] = weight
    if status is not None:
        shipments[id]["status"] = status
    return {"id": id, **shipments[id]}

@app.delete("/shipment/{id}")
def delete_shipment(id: int) -> dict[str, str]:
    if id not in shipments:
        raise HTTPException(
            status_code=404,
            detail="Shipment not found"
        )
    shipments.pop(id)
    return {"detail": f"Shipment with id #{id} is deleted!"}
