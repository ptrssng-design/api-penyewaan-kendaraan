from pydantic import BaseModel, Field


class UlasanInput(BaseModel):
    kendaraan_id: int = Field(gt=0, le=2_147_483_647)
    nama_penyewa: str = Field(min_length=1, max_length=100)
    rating: int = Field(ge=1, le=5)
    komentar: str = Field(default="", max_length=1000)


class UlasanResponse(UlasanInput):
    id: str
