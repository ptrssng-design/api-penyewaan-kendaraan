from fastapi import APIRouter
from app.api.v1.endpoints import (
    denda,
    kategori_kendaraan,
    kendaraan,
    pelanggan,
    pembayaran,
    pengembalian,
    penyewaan,
    tarif,
    ulasan,
    user,
)

api_router = APIRouter()
api_router.include_router(
    kategori_kendaraan.router,
    prefix="/kategori-kendaraan",
    tags=["MySQL - Kategori Kendaraan"],
)
api_router.include_router(kendaraan.router, prefix="/kendaraan", tags=["MySQL - Kendaraan"])
api_router.include_router(ulasan.router, prefix="/ulasan", tags=["MongoDB - Ulasan"])
api_router.include_router(user.router, prefix="/user", tags=["MySQL - User"])
api_router.include_router(pelanggan.router, prefix="/pelanggan", tags=["MySQL - Pelanggan"])
api_router.include_router(tarif.router, prefix="/tarif", tags=["MySQL - Tarif"])
api_router.include_router(penyewaan.router, prefix="/penyewaan", tags=["MySQL - Penyewaan"])
api_router.include_router(pembayaran.router, prefix="/pembayaran", tags=["MySQL - Pembayaran"])
api_router.include_router(
    pengembalian.router,
    prefix="/pengembalian",
    tags=["MySQL - Pengembalian"],
)
api_router.include_router(denda.router, prefix="/denda", tags=["MySQL - Denda"])
