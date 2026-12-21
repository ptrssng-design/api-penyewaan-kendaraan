from sqlalchemy import Column, Integer, String, Text
from app.core.database import Base


class KategoriKendaraan(Base):
    __tablename__ = "kategori_kendaraan"

    id_kategori = Column(Integer, primary_key=True, autoincrement=True)
    nama_kategori = Column(String(50), nullable=False, unique=True)
    deskripsi = Column(Text, nullable=True)
