from datetime import date
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class PenyewaanInput(BaseModel):
    id_pelanggan: int = Field(gt=0)
    id_kendaraan: int = Field(gt=0)
    id_tarif: int = Field(gt=0)
    id_petugas: int = Field(gt=0)
    tanggal_mulai: date
    tanggal_rencana_kembali: date
    durasi_hari: int
    harga_sewa_harian: Decimal = Field(max_digits=12, decimal_places=2)
    total_biaya: Decimal = Field(max_digits=12, decimal_places=2)
    status_penyewaan: str = Field(default="menunggu", min_length=1, max_length=25)


class PenyewaanResponse(PenyewaanInput):
    model_config = ConfigDict(from_attributes=True)

    id_penyewaan: int
