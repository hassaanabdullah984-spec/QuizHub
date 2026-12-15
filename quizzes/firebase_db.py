
import firebase_admin
from firebase_admin import credentials, firestore
from pathlib import Path
import os
import json

BASE_DIR = Path(__file__).resolve().parent.parent

if not firebase_admin._apps:

    firebase_credentials = os.getenv("FIREBASE_CREDENTIALS")

    if firebase_credentials:
        cred = credentials.Certificate(
            json.loads(firebase_credentials)
        )
    else:
        FIREBASE_KEY = BASE_DIR / "firebase-key.json"
        cred = credentials.Certificate(str(FIREBASE_KEY))

    firebase_admin.initialize_app(cred)

db = firestore.client()
