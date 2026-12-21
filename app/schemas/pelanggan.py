from pydantic import BaseModel, ConfigDict, Field


class PelangganInput(BaseModel):
    id_user: int = Field(gt=0)
    no_identitas: str = Field(min_length=1, max_length=30)
    alamat: str = Field(min_length=1)


class PelangganResponse(PelangganInput):
    model_config = ConfigDict(from_attributes=True)

    id_pelanggan: int
