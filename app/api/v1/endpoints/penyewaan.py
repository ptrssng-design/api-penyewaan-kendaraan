from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from app.api.deps import get_db
from app.repositories import penyewaan_repository as repo
from app.schemas.penyewaan import PenyewaanInput, PenyewaanResponse

router = APIRouter()


def get_or_404(item_id: int, db: Session = Depends(get_db)):
    item = repo.get_by_id(db, item_id)
    if item is None:
        raise HTTPException(404, "Penyewaan tidak ditemukan")
    return item


@router.post("", response_model=PenyewaanResponse, status_code=201)
def create_penyewaan(data: PenyewaanInput, db: Session = Depends(get_db)):
    try:
        return repo.create(db, data)
    except IntegrityError as e:
        db.rollback()
        if "duplicate" in str(e.orig).lower():
            raise HTTPException(409, "Data penyewaan duplikat")
        raise HTTPException(400, "Relasi penyewaan tidak valid atau data tidak sesuai")


@router.get("", response_model=list[PenyewaanResponse])
def list_penyewaan(db: Session = Depends(get_db)):
    return repo.get_all(db)


@router.put("/{item_id}", response_model=PenyewaanResponse)
def update_penyewaan(
    data: PenyewaanInput,
    item=Depends(get_or_404),
    db: Session = Depends(get_db),
):
    try:
        return repo.update(db, item, data)
    except IntegrityError as e:
        db.rollback()
        if "duplicate" in str(e.orig).lower():
            raise HTTPException(409, "Data penyewaan duplikat")
        raise HTTPException(400, "Relasi penyewaan tidak valid atau data tidak sesuai")


@router.delete("/{item_id}")
def delete_penyewaan(item=Depends(get_or_404), db: Session = Depends(get_db)):
    try:
        repo.delete(db, item)
    except IntegrityError:
        db.rollback()
        raise HTTPException(400, "Penyewaan masih digunakan oleh data transaksi")
    return {"message": "Penyewaan berhasil dihapus"}
