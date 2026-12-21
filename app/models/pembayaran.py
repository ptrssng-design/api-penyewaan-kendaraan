from sqlalchemy import Column, DateTime, ForeignKey, Integer, Numeric, String, text
from app.core.database import Base


class Pembayaran(Base):
    __tablename__ = "pembayaran"

    id_pembayaran = Column(Integer, primary_key=True, autoincrement=True)
    id_penyewaan = Column(
        Integer, ForeignKey("penyewaan.id_penyewaan"), nullable=False
    )
    tanggal_pembayaran = Column(DateTime, nullable=False)
    jumlah_pembayaran = Column(Numeric(12, 2), nullable=False)
    metode_pembayaran = Column(String(30), nullable=False)
    status_pembayaran = Column(
        String(20),
        nullable=False,
        default="belum dibayar",
        server_default=text("'belum dibayar'"),
    )
