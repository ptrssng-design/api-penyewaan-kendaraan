from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from app.api.deps import get_db
from app.repositories import user_repository as repo
from app.schemas.user import UserInput, UserResponse

router = APIRouter()


def get_or_404(user_id: int, db: Session = Depends(get_db)):
    user = repo.get_by_id(db, user_id)
    if user is None:
        raise HTTPException(404, "User tidak ditemukan")
    return user


@router.post("", response_model=UserResponse, status_code=201)
def create_user(data: UserInput, db: Session = Depends(get_db)):
    try:
        return repo.create(db, data)
    except IntegrityError as e:
        db.rollback()
        err_msg = str(e.orig).lower()
        if "duplicate" in err_msg:
            raise HTTPException(409, "Username atau email sudah terdaftar")
        raise HTTPException(400, "Data user tidak valid")


@router.get("", response_model=list[UserResponse])
def list_users(db: Session = Depends(get_db)):
    return repo.get_all(db)


@router.put("/{user_id}", response_model=UserResponse)
def update_user(
    data: UserInput,
    user=Depends(get_or_404),
    db: Session = Depends(get_db),
):
    try:
        return repo.update(db, user, data)
    except IntegrityError as e:
        db.rollback()
        err_msg = str(e.orig).lower()
        if "duplicate" in err_msg:
            raise HTTPException(409, "Username atau email sudah terdaftar")
        raise HTTPException(400, "Data user tidak valid")


@router.delete("/{user_id}")
def delete_user(user=Depends(get_or_404), db: Session = Depends(get_db)):
    try:
        repo.delete(db, user)
    except IntegrityError:
        db.rollback()
        raise HTTPException(400, "User masih digunakan oleh data lain")
    return {"message": "User berhasil dihapus"}
