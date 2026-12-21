from sqlalchemy.orm import Session
from app.models.denda import Denda
from app.schemas.denda import DendaInput


def get_all(db: Session):
    return db.query(Denda).all()


def get_by_id(db: Session, item_id: int):
    return db.get(Denda, item_id)


def create(db: Session, data: DendaInput):
    item = Denda(**data.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


def update(db: Session, item: Denda, data: DendaInput):
    for field, value in data.model_dump().items():
        setattr(item, field, value)
    db.commit()
    db.refresh(item)
    return item


def delete(db: Session, item: Denda):
    db.delete(item)
    db.commit()
