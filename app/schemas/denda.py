from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class DendaInput(BaseModel):
    id_pengembalian: int = Field(gt=0)
    jumlah_hari_terlambat: int
    tarif_denda_per_hari: Decimal = Field(max_digits=12, decimal_places=2)
    total_denda: Decimal = Field(max_digits=12, decimal_places=2)
    status_pembayaran: str = Field(
        default="belum dibayar", min_length=1, max_length=20
    )


class DendaResponse(DendaInput):
    model_config = ConfigDict(from_attributes=True)

    id_denda: int
