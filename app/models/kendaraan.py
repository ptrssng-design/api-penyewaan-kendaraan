from sqlalchemy import Column, Integer, SmallInteger, String
from app.core.database import Base


class Kendaraan(Base):
    __tablename__ = "kendaraan"

    id_kendaraan = Column(Integer, primary_key=True, autoincrement=True)
    id_kategori = Column(Integer, nullable=False)
    nomor_polisi = Column(String(15), nullable=False, unique=True)
    merek = Column(String(50), nullable=False)
    model = Column(String(50), nullable=False)
    tahun = Column(SmallInteger, nullable=False)
    warna = Column(String(30), nullable=False)
    status_kendaraan = Column(String(20), nullable=False, default="tersedia")
