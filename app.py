from fastapi import FastAPI, HTTPException, status
from api.shipment import router
from database.session import  engine
from database.models import Shipment
from sqlmodel import SQLModel
app = FastAPI()
SQLModel.metadata.create_all(bind=engine)

app.include_router(router)