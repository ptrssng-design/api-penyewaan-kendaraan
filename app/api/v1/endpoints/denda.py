from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from app.api.deps import get_db
from app.repositories import denda_repository as repo
from app.schemas.denda import DendaInput, DendaResponse

router = APIRouter()


def get_or_404(item_id: int, db: Session = Depends(get_db)):
    item = repo.get_by_id(db, item_id)
    if item is None:
        raise HTTPException(404, "Denda tidak ditemukan")
    return item


@router.post("", response_model=DendaResponse, status_code=201)
def create_denda(data: DendaInput, db: Session = Depends(get_db)):
    try:
        return repo.create(db, data)
    except IntegrityError as e:
        db.rollback()
        err_msg = str(e.orig).lower()
        if "duplicate" in err_msg:
            raise HTTPException(409, "Pengembalian sudah memiliki data denda")
        raise HTTPException(400, "ID pengembalian tidak ditemukan atau data denda tidak valid")


@router.get("", response_model=list[DendaResponse])
def list_denda(db: Session = Depends(get_db)):
    return repo.get_all(db)


@router.put("/{item_id}", response_model=DendaResponse)
def update_denda(data: DendaInput, item=Depends(get_or_404), db: Session = Depends(get_db)):
    try:
        return repo.update(db, item, data)
    except IntegrityError as e:
        db.rollback()
        err_msg = str(e.orig).lower()
        if "duplicate" in err_msg:
            raise HTTPException(409, "Pengembalian sudah memiliki data denda")
        raise HTTPException(400, "ID pengembalian tidak ditemukan atau data denda tidak valid")


@router.delete("/{item_id}")
def delete_denda(item=Depends(get_or_404), db: Session = Depends(get_db)):
    try:
        repo.delete(db, item)
    except IntegrityError:
        db.rollback()
        raise HTTPException(400, "Denda masih digunakan oleh data lain")
    return {"message": "Denda berhasil dihapus"}
