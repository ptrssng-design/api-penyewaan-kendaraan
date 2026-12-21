from decimal import Decimal
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class TarifInput(BaseModel):
    id_kendaraan: int = Field(gt=0)
    jenis_tarif: str = Field(min_length=1, max_length=50)
    harga_sewa_per_hari: Decimal = Field(max_digits=12, decimal_places=2)
    tarif_denda_per_hari: Decimal = Field(max_digits=12, decimal_places=2)
    keterangan: Optional[str] = None
    status_aktif: bool = True


class TarifResponse(TarifInput):
    model_config = ConfigDict(from_attributes=True)

    id_tarif: int
