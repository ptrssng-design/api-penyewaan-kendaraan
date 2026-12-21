from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from app.api.deps import get_db
from app.repositories import pelanggan_repository as repo
from app.schemas.pelanggan import PelangganInput, PelangganResponse

router = APIRouter()


def get_or_404(item_id: int, db: Session = Depends(get_db)):
    item = repo.get_by_id(db, item_id)
    if item is None:
        raise HTTPException(404, "Pelanggan tidak ditemukan")
    return item


@router.post("", response_model=PelangganResponse, status_code=201)
def create_pelanggan(data: PelangganInput, db: Session = Depends(get_db)):
    try:
        return repo.create(db, data)
    except IntegrityError as e:
        db.rollback()
        err_msg = str(e.orig).lower()
        if "duplicate" in err_msg:
            raise HTTPException(409, "ID user atau nomor identitas sudah terdaftar")
        raise HTTPException(400, "ID user tidak ditemukan atau data pelanggan tidak valid")


@router.get("", response_model=list[PelangganResponse])
def list_pelanggan(db: Session = Depends(get_db)):
    return repo.get_all(db)


@router.put("/{item_id}", response_model=PelangganResponse)
def update_pelanggan(
    data: PelangganInput,
    item=Depends(get_or_404),
    db: Session = Depends(get_db),
):
    try:
        return repo.update(db, item, data)
    except IntegrityError as e:
        db.rollback()
        err_msg = str(e.orig).lower()
        if "duplicate" in err_msg:
            raise HTTPException(409, "ID user atau nomor identitas sudah terdaftar")
        raise HTTPException(400, "ID user tidak ditemukan atau data pelanggan tidak valid")


@router.delete("/{item_id}")
def delete_pelanggan(item=Depends(get_or_404), db: Session = Depends(get_db)):
    try:
        repo.delete(db, item)
    except IntegrityError:
        db.rollback()
        raise HTTPException(400, "Pelanggan masih digunakan oleh data penyewaan")
    return {"message": "Pelanggan berhasil dihapus"}
