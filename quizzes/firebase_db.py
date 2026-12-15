import firebase_admin
from firebase_admin import credentials, firestore
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
FIREBASE_KEY = BASE_DIR / "firebase-key.json"

if not firebase_admin._apps:
    cred = credentials.Certificate(str(FIREBASE_KEY))
    firebase_admin.initialize_app(cred)

db = firestore.client()