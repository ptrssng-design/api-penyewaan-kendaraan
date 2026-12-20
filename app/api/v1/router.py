from fastapi import APIRouter
from app.api.v1.endpoints import kendaraan, ulasan

api_router = APIRouter()
api_router.include_router(kendaraan.router, prefix="/kendaraan", tags=["MySQL - Kendaraan"])
api_router.include_router(ulasan.router, prefix="/ulasan", tags=["MongoDB - Ulasan"])
