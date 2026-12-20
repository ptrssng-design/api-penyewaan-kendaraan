from fastapi import FastAPI
from app.api.v1.router import api_router
from app.core.database import Base, engine

Base.metadata.create_all(engine)

app = FastAPI(title="API Penyewaan Kendaraan (MySQL + MongoDB)")

@app.get("/")
def root():
    return {"message": "API Penyewaan Kendaraan Aktif!"}

app.include_router(api_router, prefix="/api/v1")
