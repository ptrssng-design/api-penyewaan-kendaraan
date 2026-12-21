from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from app.api.deps import get_db
from app.repositories import kategori_kendaraan_repository as repo
from app.schemas.kategori_kendaraan import KategoriKendaraanInput, KategoriKendaraanResponse

router = APIRouter()


def get_or_404(kategori_id: int, db: Session = Depends(get_db)):
    kategori = repo.get_by_id(db, kategori_id)
    if kategori is None:
        raise HTTPException(404, "Kategori kendaraan tidak ditemukan")
    return kategori


@router.post("", response_model=KategoriKendaraanResponse, status_code=201)
def create_kategori_kendaraan(data: KategoriKendaraanInput, db: Session = Depends(get_db)):
    try:
        return repo.create(db, data)
    except IntegrityError as e:
        db.rollback()
        err_msg = str(e.orig).lower()
        if "duplicate" in err_msg:
            raise HTTPException(409, "Nama kategori kendaraan sudah terdaftar")
        raise HTTPException(400, "Data kategori kendaraan tidak valid")


@router.get("", response_model=list[KategoriKendaraanResponse])
def list_kategori_kendaraan(db: Session = Depends(get_db)):
    return repo.get_all(db)


@router.put("/{kategori_id}", response_model=KategoriKendaraanResponse)
def update_kategori_kendaraan(
    data: KategoriKendaraanInput,
    kategori=Depends(get_or_404),
    db: Session = Depends(get_db),
):
    try:
        return repo.update(db, kategori, data)
    except IntegrityError as e:
        db.rollback()
        err_msg = str(e.orig).lower()
        if "duplicate" in err_msg:
            raise HTTPException(409, "Nama kategori kendaraan sudah terdaftar")
        raise HTTPException(400, "Data kategori kendaraan tidak valid")


@router.delete("/{kategori_id}")
def delete_kategori_kendaraan(kategori=Depends(get_or_404), db: Session = Depends(get_db)):
    try:
        repo.delete(db, kategori)
    except IntegrityError:
        db.rollback()
        raise HTTPException(400, "Kategori kendaraan masih digunakan oleh data kendaraan")
    return {"message": "Kategori kendaraan berhasil dihapus"}
