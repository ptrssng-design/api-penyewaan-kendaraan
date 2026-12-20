from pydantic import BaseModel, ConfigDict, Field


class KendaraanInput(BaseModel):
    id_kategori: int = Field(gt=0)
    nomor_polisi: str = Field(min_length=1, max_length=15)
    merek: str = Field(min_length=1, max_length=50)
    model: str = Field(min_length=1, max_length=50)
    tahun: int = Field(ge=1900, le=2100)
    warna: str = Field(min_length=1, max_length=30)
    status_kendaraan: str = Field(default="tersedia", min_length=1, max_length=20)


class KendaraanResponse(KendaraanInput):
    model_config = ConfigDict(from_attributes=True)

    id_kendaraan: int
