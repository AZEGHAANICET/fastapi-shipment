from datetime import datetime, timedelta

from api.schemas.shipment import ShipmentCreate, ShipmentUpdate
from database.models import Shipment, ShipmentStatus
from sqlalchemy.orm import Session

class ShipmentService:
    def __init__(self, db: Session):
        self.db = db

    def get(self, id: int)-> Shipment:
        return self.db.query(Shipment).get(id)

    def add(self, shipment_create:ShipmentCreate)-> Shipment:
        new_shipment = Shipment(
            **shipment_create.model_dump(),
            status=ShipmentStatus.placed,
            estimated_delivery = datetime.now()+timedelta(days=3)
        )
        self.db.add(new_shipment)
        self.db.commit()
        self.db.refresh(new_shipment)
        return new_shipment

    def update(self, id:int, shipment_update:ShipmentUpdate)-> Shipment:
        shipment = self.get(id)
        shipment.sqlmodel_update(shipment_update)
        self.db.commit()
        self.db.refresh(shipment)
        return shipment

    def delete(self, id:int)-> Shipment:
        shipment = self.get(id)
        self.db.delete(shipment)
        self.db.commit()
