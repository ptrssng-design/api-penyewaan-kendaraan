from pydantic import BaseModel, ConfigDict, Field


class UserInput(BaseModel):
    nama: str = Field(min_length=1, max_length=100)
    username: str = Field(min_length=1, max_length=50)
    password: str = Field(min_length=1, max_length=255)
    email: str = Field(min_length=1, max_length=100)
    no_hp: str = Field(min_length=1, max_length=15)
    role: str = Field(min_length=1, max_length=20)


class UserResponse(UserInput):
    model_config = ConfigDict(from_attributes=True)

    password: str = Field(exclude=True)
    id_user: int
