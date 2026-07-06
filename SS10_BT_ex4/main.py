from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from data import Base, engine, get_db
from model import ShipmentModel
from schemas import ShipmentResponse

app = FastAPI()

Base.metadata.create_all(bind=engine)


@app.get("/shipments/{shipment_id}", response_model=ShipmentResponse)
def get_shipment(shipment_id: int,db: Session = Depends(get_db)):
    shipment = (
        db.query(ShipmentModel).filter(ShipmentModel.id == shipment_id).first())

    if shipment is None:
        raise HTTPException(
            status_code=404,
            detail="Không tìm thấy vận đơn"
        )

    return shipment