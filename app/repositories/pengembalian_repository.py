from sqlalchemy.orm import Session
from app.models.pengembalian import Pengembalian
from app.schemas.pengembalian import PengembalianInput


def get_all(db: Session):
    return db.query(Pengembalian).all()


def get_by_id(db: Session, item_id: int):
    return db.get(Pengembalian, item_id)


def create(db: Session, data: PengembalianInput):
    item = Pengembalian(**data.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


def update(db: Session, item: Pengembalian, data: PengembalianInput):
    for field, value in data.model_dump().items():
        setattr(item, field, value)
    db.commit()
    db.refresh(item)
    return item


def delete(db: Session, item: Pengembalian):
    db.delete(item)
    db.commit()
