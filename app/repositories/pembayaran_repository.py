from sqlalchemy.orm import Session
from app.models.pembayaran import Pembayaran
from app.schemas.pembayaran import PembayaranInput


def get_all(db: Session):
    return db.query(Pembayaran).all()


def get_by_id(db: Session, item_id: int):
    return db.get(Pembayaran, item_id)


def create(db: Session, data: PembayaranInput):
    item = Pembayaran(**data.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


def update(db: Session, item: Pembayaran, data: PembayaranInput):
    for field, value in data.model_dump().items():
        setattr(item, field, value)
    db.commit()
    db.refresh(item)
    return item


def delete(db: Session, item: Pembayaran):
    db.delete(item)
    db.commit()
