from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class PengembalianInput(BaseModel):
    id_penyewaan: int = Field(gt=0)
    id_petugas: int = Field(gt=0)
    tanggal_aktual_kembali: datetime
    kondisi_kendaraan: str = Field(min_length=1, max_length=50)
    catatan: Optional[str] = None


class PengembalianResponse(PengembalianInput):
    model_config = ConfigDict(from_attributes=True)

    id_pengembalian: int
