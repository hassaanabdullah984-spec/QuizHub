
import os
from pymongo import MongoClient
from dotenv import load_dotenv
from pathlib import Path

# Load environment variables
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

# MongoDB connection
MONGODB_URI = os.getenv("MONGODB_URI")
DB_NAME = os.getenv("DB_NAME")

client = MongoClient(
    MONGODB_URI,
    serverSelectionTimeoutMS=5000
)

db = client[DB_NAME]

# Collections
users_collection = db["users"]
subjects_collection = db["subjects"]
questions_collection = db["questions"]
results_collection = db["results"]
certificates_collection = db["certificates"]

students_collection = db["students"]