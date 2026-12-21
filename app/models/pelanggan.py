from sqlalchemy import Column, ForeignKey, Integer, String, Text
from app.core.database import Base


class Pelanggan(Base):
    __tablename__ = "pelanggan"

    id_pelanggan = Column(Integer, primary_key=True, autoincrement=True)
    id_user = Column(Integer, ForeignKey("user.id_user"), nullable=False, unique=True)
    no_identitas = Column(String(30), nullable=False, unique=True)
    alamat = Column(Text, nullable=False)
