from sqlalchemy.orm import Session
from app.models.tarif import Tarif
from app.schemas.tarif import TarifInput


def get_all(db: Session):
    return db.query(Tarif).all()


def get_by_id(db: Session, item_id: int):
    return db.get(Tarif, item_id)


def create(db: Session, data: TarifInput):
    item = Tarif(**data.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


def update(db: Session, item: Tarif, data: TarifInput):
    for field, value in data.model_dump().items():
        setattr(item, field, value)
    db.commit()
    db.refresh(item)
    return item


def delete(db: Session, item: Tarif):
    db.delete(item)
    db.commit()
