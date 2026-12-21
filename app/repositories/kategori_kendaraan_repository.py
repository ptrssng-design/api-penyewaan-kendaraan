from sqlalchemy.orm import Session
from app.models.kategori_kendaraan import KategoriKendaraan
from app.schemas.kategori_kendaraan import KategoriKendaraanInput


def get_all(db: Session):
    return db.query(KategoriKendaraan).all()


def get_by_id(db: Session, kategori_id: int):
    return db.get(KategoriKendaraan, kategori_id)


def create(db: Session, data: KategoriKendaraanInput):
    kategori = KategoriKendaraan(**data.model_dump())
    db.add(kategori)
    db.commit()
    db.refresh(kategori)
    return kategori


def update(db: Session, kategori: KategoriKendaraan, data: KategoriKendaraanInput):
    for field, value in data.model_dump().items():
        setattr(kategori, field, value)
    db.commit()
    db.refresh(kategori)
    return kategori


def delete(db: Session, kategori: KategoriKendaraan):
    db.delete(kategori)
    db.commit()
