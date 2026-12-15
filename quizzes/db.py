
from .firebase_db import db

# Firebase Firestore collections
users_collection = db.collection("users")
subjects_collection = db.collection("subjects")
questions_collection = db.collection("questions")
results_collection = db.collection("results")
certificates_collection = db.collection("certificates")
students_collection = db.collection("students")
