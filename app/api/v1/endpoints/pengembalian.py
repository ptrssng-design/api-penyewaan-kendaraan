from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from app.api.deps import get_db
from app.repositories import pengembalian_repository as repo
from app.schemas.pengembalian import PengembalianInput, PengembalianResponse

router = APIRouter()


def get_or_404(item_id: int, db: Session = Depends(get_db)):
    item = repo.get_by_id(db, item_id)
    if item is None:
        raise HTTPException(404, "Pengembalian tidak ditemukan")
    return item


@router.post("", response_model=PengembalianResponse, status_code=201)
def create_pengembalian(data: PengembalianInput, db: Session = Depends(get_db)):
    try:
        return repo.create(db, data)
    except IntegrityError as e:
        db.rollback()
        err_msg = str(e.orig).lower()
        if "duplicate" in err_msg:
            raise HTTPException(409, "Penyewaan sudah memiliki data pengembalian")
        raise HTTPException(400, "Relasi pengembalian tidak valid atau data tidak sesuai")


@router.get("", response_model=list[PengembalianResponse])
def list_pengembalian(db: Session = Depends(get_db)):
    return repo.get_all(db)


@router.put("/{item_id}", response_model=PengembalianResponse)
def update_pengembalian(
    data: PengembalianInput,
    item=Depends(get_or_404),
    db: Session = Depends(get_db),
):
    try:
        return repo.update(db, item, data)
    except IntegrityError as e:
        db.rollback()
        err_msg = str(e.orig).lower()
        if "duplicate" in err_msg:
            raise HTTPException(409, "Penyewaan sudah memiliki data pengembalian")
        raise HTTPException(400, "Relasi pengembalian tidak valid atau data tidak sesuai")


@router.delete("/{item_id}")
def delete_pengembalian(item=Depends(get_or_404), db: Session = Depends(get_db)):
    try:
        repo.delete(db, item)
    except IntegrityError:
        db.rollback()
        raise HTTPException(400, "Pengembalian masih digunakan oleh data denda")
    return {"message": "Pengembalian berhasil dihapus"}
