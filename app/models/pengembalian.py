from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, Text
from app.core.database import Base


class Pengembalian(Base):
    __tablename__ = "pengembalian"

    id_pengembalian = Column(Integer, primary_key=True, autoincrement=True)
    id_penyewaan = Column(
        Integer, ForeignKey("penyewaan.id_penyewaan"), nullable=False, unique=True
    )
    id_petugas = Column(Integer, ForeignKey("user.id_user"), nullable=False)
    tanggal_aktual_kembali = Column(DateTime, nullable=False)
    kondisi_kendaraan = Column(String(50), nullable=False)
    catatan = Column(Text, nullable=True)
