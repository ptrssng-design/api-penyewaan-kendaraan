from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from app.api.deps import get_db
from app.repositories import pembayaran_repository as repo
from app.schemas.pembayaran import PembayaranInput, PembayaranResponse

router = APIRouter()


def get_or_404(item_id: int, db: Session = Depends(get_db)):
    item = repo.get_by_id(db, item_id)
    if item is None:
        raise HTTPException(404, "Pembayaran tidak ditemukan")
    return item


@router.post("", response_model=PembayaranResponse, status_code=201)
def create_pembayaran(data: PembayaranInput, db: Session = Depends(get_db)):
    try:
        return repo.create(db, data)
    except IntegrityError as e:
        db.rollback()
        if "duplicate" in str(e.orig).lower():
            raise HTTPException(409, "Data pembayaran duplikat")
        raise HTTPException(400, "ID penyewaan tidak ditemukan atau data pembayaran tidak valid")


@router.get("", response_model=list[PembayaranResponse])
def list_pembayaran(db: Session = Depends(get_db)):
    return repo.get_all(db)


@router.put("/{item_id}", response_model=PembayaranResponse)
def update_pembayaran(
    data: PembayaranInput,
    item=Depends(get_or_404),
    db: Session = Depends(get_db),
):
    try:
        return repo.update(db, item, data)
    except IntegrityError as e:
        db.rollback()
        if "duplicate" in str(e.orig).lower():
            raise HTTPException(409, "Data pembayaran duplikat")
        raise HTTPException(400, "ID penyewaan tidak ditemukan atau data pembayaran tidak valid")


@router.delete("/{item_id}")
def delete_pembayaran(item=Depends(get_or_404), db: Session = Depends(get_db)):
    try:
        repo.delete(db, item)
    except IntegrityError:
        db.rollback()
        raise HTTPException(400, "Pembayaran masih digunakan oleh data lain")
    return {"message": "Pembayaran berhasil dihapus"}
