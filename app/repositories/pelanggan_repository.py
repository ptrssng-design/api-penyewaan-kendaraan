from sqlalchemy.orm import Session
from app.models.pelanggan import Pelanggan
from app.schemas.pelanggan import PelangganInput


def get_all(db: Session):
    return db.query(Pelanggan).all()


def get_by_id(db: Session, item_id: int):
    return db.get(Pelanggan, item_id)


def create(db: Session, data: PelangganInput):
    pelanggan = Pelanggan(**data.model_dump())
    db.add(pelanggan)
    db.commit()
    db.refresh(pelanggan)
    return pelanggan


def update(db: Session, item: Pelanggan, data: PelangganInput):
    for field, value in data.model_dump().items():
        setattr(item, field, value)
    db.commit()
    db.refresh(item)
    return item


def delete(db: Session, item: Pelanggan):
    db.delete(item)
    db.commit()
