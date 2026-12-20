from bson import ObjectId
from fastapi import APIRouter, Depends, HTTPException
from pymongo import ReturnDocument
from app.core.mongodb import get_ulasan_collection
from app.schemas.ulasan import UlasanInput, UlasanResponse

router = APIRouter()


def parse_id(ulasan_id: str):
    if not ObjectId.is_valid(ulasan_id):
        raise HTTPException(400, "Format ID ulasan tidak valid")
    return ObjectId(ulasan_id)


def to_response(doc: dict):
    return {**doc, "id": str(doc["_id"])}


@router.post("", response_model=UlasanResponse, status_code=201)
def create_ulasan(data: UlasanInput, collection=Depends(get_ulasan_collection)):
    doc = data.model_dump()
    collection.insert_one(doc)  # insert_one menambahkan _id ke doc
    return to_response(doc)


@router.get("", response_model=list[UlasanResponse])
def list_ulasan(collection=Depends(get_ulasan_collection)):
    return [to_response(doc) for doc in collection.find()]


@router.put("/{ulasan_id}", response_model=UlasanResponse)
def update_ulasan(data: UlasanInput, oid=Depends(parse_id), collection=Depends(get_ulasan_collection)):
    doc = collection.find_one_and_update(
        {"_id": oid}, {"$set": data.model_dump()}, return_document=ReturnDocument.AFTER
    )
    if doc is None:
        raise HTTPException(404, "Ulasan tidak ditemukan")
    return to_response(doc)


@router.delete("/{ulasan_id}")
def delete_ulasan(oid=Depends(parse_id), collection=Depends(get_ulasan_collection)):
    if collection.delete_one({"_id": oid}).deleted_count == 0:
        raise HTTPException(404, "Ulasan tidak ditemukan")
    return {"message": "Ulasan berhasil dihapus"}
