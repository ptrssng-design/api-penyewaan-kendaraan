from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from app.api.deps import get_db
from app.repositories import tarif_repository as repo
from app.schemas.tarif import TarifInput, TarifResponse

router = APIRouter()


def get_or_404(item_id: int, db: Session = Depends(get_db)):
    item = repo.get_by_id(db, item_id)
    if item is None:
        raise HTTPException(404, "Tarif tidak ditemukan")
    return item


@router.post("", response_model=TarifResponse, status_code=201)
def create_tarif(data: TarifInput, db: Session = Depends(get_db)):
    try:
        return repo.create(db, data)
    except IntegrityError as e:
        db.rollback()
        if "duplicate" in str(e.orig).lower():
            raise HTTPException(409, "Data tarif duplikat")
        raise HTTPException(400, "ID kendaraan tidak ditemukan atau data tarif tidak valid")


@router.get("", response_model=list[TarifResponse])
def list_tarif(db: Session = Depends(get_db)):
    return repo.get_all(db)


@router.put("/{item_id}", response_model=TarifResponse)
def update_tarif(data: TarifInput, item=Depends(get_or_404), db: Session = Depends(get_db)):
    try:
        return repo.update(db, item, data)
    except IntegrityError as e:
        db.rollback()
        if "duplicate" in str(e.orig).lower():
            raise HTTPException(409, "Data tarif duplikat")
        raise HTTPException(400, "ID kendaraan tidak ditemukan atau data tarif tidak valid")


@router.delete("/{item_id}")
def delete_tarif(item=Depends(get_or_404), db: Session = Depends(get_db)):
    try:
        repo.delete(db, item)
    except IntegrityError:
        db.rollback()
        raise HTTPException(400, "Tarif masih digunakan oleh data penyewaan")
    return {"message": "Tarif berhasil dihapus"}
