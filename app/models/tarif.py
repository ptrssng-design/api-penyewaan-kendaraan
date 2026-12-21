from sqlalchemy import Boolean, Column, ForeignKey, Integer, Numeric, String, Text, text
from app.core.database import Base


class Tarif(Base):
    __tablename__ = "tarif"

    id_tarif = Column(Integer, primary_key=True, autoincrement=True)
    id_kendaraan = Column(Integer, ForeignKey("kendaraan.id_kendaraan"), nullable=False)
    jenis_tarif = Column(String(50), nullable=False)
    harga_sewa_per_hari = Column(Numeric(12, 2), nullable=False)
    tarif_denda_per_hari = Column(Numeric(12, 2), nullable=False)
    keterangan = Column(Text, nullable=True)
    status_aktif = Column(
        Boolean, nullable=False, default=True, server_default=text("1")
    )
