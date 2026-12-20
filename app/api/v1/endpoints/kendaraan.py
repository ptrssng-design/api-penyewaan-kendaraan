from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from app.api.deps import get_db
from app.repositories import kendaraan_repository as repo
from app.schemas.kendaraan import KendaraanInput, KendaraanResponse

router = APIRouter()


def get_or_404(kendaraan_id: int, db: Session = Depends(get_db)):
    kendaraan = repo.get_by_id(db, kendaraan_id)
    if kendaraan is None:
        raise HTTPException(404, "Kendaraan tidak ditemukan")
    return kendaraan


@router.post("", response_model=KendaraanResponse, status_code=201)
def create_kendaraan(data: KendaraanInput, db: Session = Depends(get_db)):
    try:
        return repo.create(db, data)
    except IntegrityError as e:
        db.rollback()
        err_msg = str(e.orig).lower()
        if "duplicate" in err_msg:
            raise HTTPException(409, "Nomor polisi sudah terdaftar")
        raise HTTPException(400, "ID kategori tidak ditemukan atau data tidak valid")


@router.get("", response_model=list[KendaraanResponse])
def list_kendaraan(db: Session = Depends(get_db)):
    return repo.get_all(db)


@router.put("/{kendaraan_id}", response_model=KendaraanResponse)
def update_kendaraan(data: KendaraanInput, kendaraan=Depends(get_or_404), db: Session = Depends(get_db)):
    try:
        return repo.update(db, kendaraan, data)
    except IntegrityError as e:
        db.rollback()
        err_msg = str(e.orig).lower()
        if "duplicate" in err_msg:
            raise HTTPException(409, "Nomor polisi sudah terdaftar")
        raise HTTPException(400, "ID kategori tidak ditemukan atau data tidak valid")


@router.delete("/{kendaraan_id}")
def delete_kendaraan(kendaraan=Depends(get_or_404), db: Session = Depends(get_db)):
    repo.delete(db, kendaraan)
    return {"message": "Kendaraan berhasil dihapus"}
