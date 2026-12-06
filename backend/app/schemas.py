from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field

class FarmerCreate(BaseModel):
    full_name: str = Field(min_length=2, max_length=120)
    phone: str | None = Field(default=None, max_length=20)
    preferred_language: str = "ta"

class FarmerOut(FarmerCreate):
    model_config = ConfigDict(from_attributes=True)
    id: int
    created_at: datetime

class FarmCreate(BaseModel):
    farmer_id: int
    name: str = Field(min_length=2, max_length=120)
    village: str | None = None
    district: str | None = None
    total_area_acres: float | None = Field(default=None, gt=0)

class FarmOut(FarmCreate):
    model_config = ConfigDict(from_attributes=True)
    id: int
    created_at: datetime

class FieldCreate(BaseModel):
    farm_id: int
    name: str = Field(min_length=1, max_length=120)
    crop_name: str = "tomato"
    variety: str | None = None
    area_acres: float | None = Field(default=None, gt=0)
    growth_stage: str | None = None
    soil_type: str | None = None

class FieldOut(FieldCreate):
    model_config = ConfigDict(from_attributes=True)
    id: int
    created_at: datetime

class ObservationCreate(BaseModel):
    field_id: int
    symptoms: list[str] = Field(default_factory=list)
    notes: str | None = None
    image_reference: str | None = None

class ObservationOut(ObservationCreate):
    model_config = ConfigDict(from_attributes=True)
    id: int
    observed_at: datetime
    screening_status: str
