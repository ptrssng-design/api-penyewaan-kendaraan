import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/")
MONGO_DB = os.getenv("MONGO_DB", "db_penyewaan_nosql")

client = MongoClient(MONGO_URI)
mongo_db = client[MONGO_DB]

def get_ulasan_collection():
    return mongo_db["ulasan_kendaraan"]
