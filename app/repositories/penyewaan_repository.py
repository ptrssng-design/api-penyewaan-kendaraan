from sqlalchemy.orm import Session
from app.models.penyewaan import Penyewaan
from app.schemas.penyewaan import PenyewaanInput


def get_all(db: Session):
    return db.query(Penyewaan).all()


def get_by_id(db: Session, item_id: int):
    return db.get(Penyewaan, item_id)


def create(db: Session, data: PenyewaanInput):
    item = Penyewaan(**data.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


def update(db: Session, item: Penyewaan, data: PenyewaanInput):
    for field, value in data.model_dump().items():
        setattr(item, field, value)
    db.commit()
    db.refresh(item)
    return item


def delete(db: Session, item: Penyewaan):
    db.delete(item)
    db.commit()
