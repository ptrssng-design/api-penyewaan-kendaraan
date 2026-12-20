from pydantic import BaseModel, ConfigDict, Field


class KendaraanInput(BaseModel):
    nama: str = Field(min_length=1, max_length=100)
    jenis: str = Field(min_length=1, max_length=50)
    plat_nomor: str = Field(min_length=1, max_length=15)
    harga_sewa_per_hari: int = Field(gt=0, le=1_000_000_000)
    tersedia: bool = True


class KendaraanResponse(KendaraanInput):
    model_config = ConfigDict(from_attributes=True)

    id: int
