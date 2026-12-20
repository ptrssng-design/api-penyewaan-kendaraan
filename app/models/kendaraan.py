from sqlalchemy import Boolean, Column, Integer, String
from app.core.database import Base


class Kendaraan(Base):
    __tablename__ = "kendaraan"

    id = Column(Integer, primary_key=True)
    nama = Column(String(100), nullable=False)
    jenis = Column(String(50), nullable=False)
    plat_nomor = Column(String(15), nullable=False, unique=True)
    harga_sewa_per_hari = Column(Integer, nullable=False)
    tersedia = Column(Boolean, nullable=False, default=True)
