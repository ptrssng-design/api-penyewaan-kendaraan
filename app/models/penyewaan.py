from sqlalchemy import Column, Date, ForeignKey, Integer, Numeric, String, text
from app.core.database import Base


class Penyewaan(Base):
    __tablename__ = "penyewaan"

    id_penyewaan = Column(Integer, primary_key=True, autoincrement=True)
    id_pelanggan = Column(Integer, ForeignKey("pelanggan.id_pelanggan"), nullable=False)
    id_kendaraan = Column(Integer, ForeignKey("kendaraan.id_kendaraan"), nullable=False)
    id_tarif = Column(Integer, ForeignKey("tarif.id_tarif"), nullable=False)
    id_petugas = Column(Integer, ForeignKey("user.id_user"), nullable=False)
    tanggal_mulai = Column(Date, nullable=False)
    tanggal_rencana_kembali = Column(Date, nullable=False)
    durasi_hari = Column(Integer, nullable=False)
    harga_sewa_harian = Column(Numeric(12, 2), nullable=False)
    total_biaya = Column(Numeric(12, 2), nullable=False)
    status_penyewaan = Column(
        String(25), nullable=False, default="menunggu", server_default=text("'menunggu'")
    )
