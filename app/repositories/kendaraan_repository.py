from sqlalchemy.orm import Session
from app.models.kendaraan import Kendaraan
from app.schemas.kendaraan import KendaraanInput


def get_all(db: Session):
    return db.query(Kendaraan).all()


def get_by_id(db: Session, kendaraan_id: int):
    return db.get(Kendaraan, kendaraan_id)


def create(db: Session, data: KendaraanInput):
    kendaraan = Kendaraan(**data.model_dump())
    db.add(kendaraan)
    db.commit()
    db.refresh(kendaraan)
    return kendaraan


def update(db: Session, kendaraan: Kendaraan, data: KendaraanInput):
    for field, value in data.model_dump().items():
        setattr(kendaraan, field, value)
    db.commit()
    db.refresh(kendaraan)
    return kendaraan


def delete(db: Session, kendaraan: Kendaraan):
    db.delete(kendaraan)
    db.commit()
