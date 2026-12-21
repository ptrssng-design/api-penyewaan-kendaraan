from sqlalchemy import Column, ForeignKey, Integer, Numeric, String, text
from app.core.database import Base


class Denda(Base):
    __tablename__ = "denda"

    id_denda = Column(Integer, primary_key=True, autoincrement=True)
    id_pengembalian = Column(
        Integer, ForeignKey("pengembalian.id_pengembalian"), nullable=False, unique=True
    )
    jumlah_hari_terlambat = Column(Integer, nullable=False)
    tarif_denda_per_hari = Column(Numeric(12, 2), nullable=False)
    total_denda = Column(Numeric(12, 2), nullable=False)
    status_pembayaran = Column(
        String(20),
        nullable=False,
        default="belum dibayar",
        server_default=text("'belum dibayar'"),
    )
