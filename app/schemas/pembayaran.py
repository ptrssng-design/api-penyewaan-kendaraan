from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class PembayaranInput(BaseModel):
    id_penyewaan: int = Field(gt=0)
    tanggal_pembayaran: datetime
    jumlah_pembayaran: Decimal = Field(max_digits=12, decimal_places=2)
    metode_pembayaran: str = Field(min_length=1, max_length=30)
    status_pembayaran: str = Field(
        default="belum dibayar", min_length=1, max_length=20
    )


class PembayaranResponse(PembayaranInput):
    model_config = ConfigDict(from_attributes=True)

    id_pembayaran: int
