import os

from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()

MONGODB_URI = os.getenv("MONGODB_URI")
DATABASE_NAME = os.getenv("DATABASE_NAME")

client = MongoClient(MONGODB_URI)

database = client[DATABASE_NAME]

clinics_collection = database["clinics"]


def test_connection():
    client.admin.command("ping")
    print("MongoDB connected successfully!")