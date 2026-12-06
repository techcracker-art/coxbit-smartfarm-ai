from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .database import Base, engine
from . import models  # noqa: F401 - registers SQLAlchemy models
from .routes import router as farm_data_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    # create_all is convenient for the first local prototype.
    # Use Alembic migrations before production or shared field trials.
    Base.metadata.create_all(bind=engine)
    yield

app = FastAPI(
    title="COXBIT SmartFarm AI API",
    version="0.2.0",
    description="Farm, field and crop-observation API for the COXBIT SmartFarm AI prototype.",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origin_regex=r"https?://(localhost|127\\.0\\.0\\.1)(:\\d+)?",
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(farm_data_router)

@app.get("/")
def root():
    return {"project": "COXBIT SmartFarm AI", "api_version": "0.2.0", "docs": "/docs"}

@app.get("/health")
def health_check():
    return {"status": "ok", "project": "COXBIT SmartFarm AI"}
