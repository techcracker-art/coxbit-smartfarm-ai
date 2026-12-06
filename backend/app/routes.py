from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session
from .database import get_db
from . import models, schemas

router = APIRouter(prefix="/api/v1", tags=["Farm data"])

@router.post("/farmers", response_model=schemas.FarmerOut, status_code=201)
def create_farmer(payload: schemas.FarmerCreate, db: Session = Depends(get_db)):
    farmer = models.Farmer(**payload.model_dump())
    db.add(farmer)
    try:
        db.commit()
    except Exception:
        db.rollback()
        raise HTTPException(status_code=409, detail="Could not create farmer. The phone number may already exist.")
    db.refresh(farmer)
    return farmer

@router.get("/farmers", response_model=list[schemas.FarmerOut])
def list_farmers(db: Session = Depends(get_db)):
    return db.scalars(select(models.Farmer).order_by(models.Farmer.id.desc())).all()

@router.post("/farms", response_model=schemas.FarmOut, status_code=201)
def create_farm(payload: schemas.FarmCreate, db: Session = Depends(get_db)):
    if db.get(models.Farmer, payload.farmer_id) is None:
        raise HTTPException(status_code=404, detail="Farmer not found")
    farm = models.Farm(**payload.model_dump())
    db.add(farm)
    db.commit()
    db.refresh(farm)
    return farm

@router.get("/farms", response_model=list[schemas.FarmOut])
def list_farms(farmer_id: int | None = None, db: Session = Depends(get_db)):
    query = select(models.Farm).order_by(models.Farm.id.desc())
    if farmer_id is not None:
        query = query.where(models.Farm.farmer_id == farmer_id)
    return db.scalars(query).all()

@router.post("/fields", response_model=schemas.FieldOut, status_code=201)
def create_field(payload: schemas.FieldCreate, db: Session = Depends(get_db)):
    if db.get(models.Farm, payload.farm_id) is None:
        raise HTTPException(status_code=404, detail="Farm not found")
    field = models.Field(**payload.model_dump())
    db.add(field)
    db.commit()
    db.refresh(field)
    return field

@router.get("/fields", response_model=list[schemas.FieldOut])
def list_fields(farm_id: int | None = None, db: Session = Depends(get_db)):
    query = select(models.Field).order_by(models.Field.id.desc())
    if farm_id is not None:
        query = query.where(models.Field.farm_id == farm_id)
    return db.scalars(query).all()

@router.post("/observations", response_model=schemas.ObservationOut, status_code=201)
def create_observation(payload: schemas.ObservationCreate, db: Session = Depends(get_db)):
    if db.get(models.Field, payload.field_id) is None:
        raise HTTPException(status_code=404, detail="Field not found")
    observation = models.CropObservation(**payload.model_dump())
    db.add(observation)
    db.commit()
    db.refresh(observation)
    return observation

@router.get("/observations", response_model=list[schemas.ObservationOut])
def list_observations(field_id: int | None = None, db: Session = Depends(get_db)):
    query = select(models.CropObservation).order_by(models.CropObservation.observed_at.desc())
    if field_id is not None:
        query = query.where(models.CropObservation.field_id == field_id)
    return db.scalars(query).all()
