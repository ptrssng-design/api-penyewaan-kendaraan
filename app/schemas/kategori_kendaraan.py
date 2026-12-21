from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class KategoriKendaraanInput(BaseModel):
    nama_kategori: str = Field(min_length=1, max_length=50)
    deskripsi: Optional[str] = None


class KategoriKendaraanResponse(KategoriKendaraanInput):
    model_config = ConfigDict(from_attributes=True)

    id_kategori: int
