
import json
import re
import uuid

from datetime import datetime, timezone

from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import ensure_csrf_cookie
from django.core.validators import validate_email
from django.core.exceptions import ValidationError
from django.contrib.auth.hashers import make_password, check_password

from .db import (
    subjects_collection,
    questions_collection,
    results_collection,
    certificates_collection,
    students_collection
)


# =========================================
# FIRESTORE HELPER FUNCTIONS
# =========================================

def find_one(collection, filters):
    for document in collection.stream():
        record = document.to_dict() or {}

        if all(record.get(key) == value for key, value in filters.items()):
            return document.id, record

    return None, None


def get_records(collection, filters=None, sort_field=None, descending=False):
    records = []

    for document in collection.stream():
        record = document.to_dict() or {}
        record["_document_id"] = document.id

        if filters and not all(
            record.get(key) == value
            for key, value in filters.items()
        ):
            continue

        records.append(record)

    if sort_field:
        records.sort(
            key=lambda item: str(item.get(sort_field, "")),
            reverse=descending
        )

    for record in records:
        record.pop("_document_id", None)

    return records


# =========================================
# HOMEPAGE
# =========================================

def home(request):
    subjects = get_records(
        subjects_collection,
        filters={"active": True},
        sort_field="semester"
    )

    return render(request, "index.html", {
        "subjects": subjects
    })


# =========================================
# LOGIN PAGE
# =========================================

@ensure_csrf_cookie
def login_page(request):
    if request.session.get("student_id"):
        return redirect("home")

    return render(request, "login.html")


# =========================================
# SIGNUP PAGE
# =========================================

@ensure_csrf_cookie
def signup_page(request):
    if request.session.get("student_id"):
        return redirect("home")

    return render(request, "signup.html")


# =========================================
# SET PASSWORD PAGE
# =========================================

@ensure_csrf_cookie
def set_password_page(request):
    if request.session.get("student_id"):
        return redirect("home")

    return render(request, "set-password.html")


# =========================================
# STUDENT LOGIN API
# =========================================

@require_POST
def login_student(request):
    try:
        data = json.loads(request.body)

        student_id = str(data.get("student_id", "")).strip()
        password = str(data.get("password", ""))

        if not student_id or not password:
            return JsonResponse({
                "success": False,
                "message": "Student ID and password are required."
            }, status=400)

        _, student = find_one(
            students_collection,
            {"student_id": student_id}
        )

        if not student:
            return JsonResponse({
                "success": False,
                "message": "Invalid Student ID or password."
            }, status=401)

        password_hash = student.get("password")

        if not password_hash or not check_password(password, password_hash):
            return JsonResponse({
                "success": False,
                "message": "Invalid Student ID or password."
            }, status=401)

        request.session.flush()
        request.session["student_id"] = student_id

        return JsonResponse({
            "success": True,
            "message": "Login successful!",
            "redirect_url": "/"
        })

    except (ValueError, TypeError):
        return JsonResponse({
            "success": False,
            "message": "Invalid login data."
        }, status=400)


# =========================================
# STUDENT SIGNUP API
# =========================================

@require_POST
def signup_student(request):
    try:
        data = json.loads(request.body)

        name = str(data.get("name", "")).strip()
        student_id = str(data.get("student_id", "")).strip()
        email = str(data.get("email", "")).strip().lower()
        password = str(data.get("password", ""))
        confirm_password = str(data.get("confirm_password", ""))

        if (
            len(name) < 3
            or len(name) > 60
            or not re.fullmatch(
                r"[^\W\d_]+(?:[ '-][^\W\d_]+)*",
                name,
                flags=re.UNICODE
            )
        ):
            return JsonResponse({
                "success": False,
                "field": "name",
                "message": "Enter a valid name."
            }, status=400)

        if not re.fullmatch(r"[A-Za-z0-9_-]{3,20}", student_id):
            return JsonResponse({
                "success": False,
                "field": "student_id",
                "message": "Student ID must contain 3–20 valid characters."
            }, status=400)

        try:
            validate_email(email)
        except ValidationError:
            return JsonResponse({
                "success": False,
                "field": "email",
                "message": "Enter a valid email address."
            }, status=400)

        if len(password) < 8:
            return JsonResponse({
                "success": False,
                "field": "password",
                "message": "Password must contain at least 8 characters."
            }, status=400)

        if password != confirm_password:
            return JsonResponse({
                "success": False,
                "field": "confirm_password",
                "message": "Passwords do not match."
            }, status=400)

        _, existing_student = find_one(
            students_collection,
            {"student_id": student_id}
        )

        if existing_student:
            return JsonResponse({
                "success": False,
                "field": "student_id",
                "message": "This Student ID is already registered. Please login or set your password."
            }, status=400)

        _, existing_email = find_one(
            students_collection,
            {"email": email}
        )

        if existing_email:
            return JsonResponse({
                "success": False,
                "field": "email",
                "message": "This email address is already registered."
            }, status=400)

        student = {
            "name": name,
            "student_id": student_id,
            "email": email,
            "password": make_password(password),
            "registered_at": datetime.now(timezone.utc)
        }

        students_collection.document(student_id).set(student)

        request.session.flush()
        request.session["student_id"] = student_id

        return JsonResponse({
            "success": True,
            "message": "Account created successfully!",
            "redirect_url": "/"
        })

    except (ValueError, TypeError):
        return JsonResponse({
            "success": False,
            "message": "Invalid signup data."
        }, status=400)


# =========================================
# SET PASSWORD FOR EXISTING STUDENTS
# =========================================

@require_POST
def activate_existing_student(request):
    try:
        data = json.loads(request.body)

        student_id = str(data.get("student_id", "")).strip()
        email = str(data.get("email", "")).strip().lower()
        password = str(data.get("password", ""))
        confirm_password = str(data.get("confirm_password", ""))

        if not student_id or not email:
            return JsonResponse({
                "success": False,
                "message": "Student ID and email are required."
            }, status=400)

        try:
            validate_email(email)
        except ValidationError:
            return JsonResponse({
                "success": False,
                "field": "email",
                "message": "Enter a valid email address."
            }, status=400)

        if len(password) < 8:
            return JsonResponse({
                "success": False,
                "field": "password",
                "message": "Password must contain at least 8 characters."
            }, status=400)

        if password != confirm_password:
            return JsonResponse({
                "success": False,
                "field": "confirm_password",
                "message": "Passwords do not match."
            }, status=400)

        document_id, student = find_one(
            students_collection,
            {
                "student_id": student_id,
                "email": email
            }
        )

        if not student:
            return JsonResponse({
                "success": False,
                "message": "Student ID or registered email is incorrect."
            }, status=404)

        if student.get("password"):
            return JsonResponse({
                "success": False,
                "message": "A password is already set. Please login."
            }, status=400)

        students_collection.document(document_id).update({
            "password": make_password(password)
        })

        request.session.flush()
        request.session["student_id"] = student_id

        return JsonResponse({
            "success": True,
            "message": "Password created successfully!",
            "redirect_url": "/"
        })

    except (ValueError, TypeError):
        return JsonResponse({
            "success": False,
            "message": "Invalid password setup data."
        }, status=400)


# =========================================
# QUIZ PAGE
# =========================================

@ensure_csrf_cookie
def quiz_page(request):
    if not request.session.get("student_id"):
        return redirect("login")

    category = request.GET.get("category", "").strip()

    questions = get_records(
        questions_collection,
        filters={"subject": category}
    )

    return render(request, "quiz-page.html", {
        "category": category,
        "questions": questions
    })


# =========================================
# SAVE QUIZ RESULT AND CERTIFICATE
# =========================================

@require_POST
def save_quiz_result(request):
    try:
        data = json.loads(request.body)

        student_id = request.session.get("student_id")

        if not student_id:
            return JsonResponse({
                "success": False,
                "message": "Please login before generating your certificate."
            }, status=401)

        _, student = find_one(
            students_collection,
            {"student_id": student_id}
        )

        if not student:
            request.session.flush()

            return JsonResponse({
                "success": False,
                "message": "Student account not found. Please login again."
            }, status=404)

        subject = str(data.get("subject", "")).strip()

        score = int(data.get("score", 0))
        total_questions = int(data.get("total_questions", 0))

        if not subject:
            return JsonResponse({
                "success": False,
                "message": "Subject name is required."
            }, status=400)

        if total_questions <= 0 or score < 0 or score > total_questions:
            return JsonResponse({
                "success": False,
                "message": "Invalid quiz score."
            }, status=400)

        percentage = round((score / total_questions) * 100, 2)

        completed_at = datetime.now(timezone.utc)

        certificate_id = "QH-" + uuid.uuid4().hex[:12].upper()

        student_name = student["name"]

        result = {
            "student_name": student_name,
            "student_id": student_id,
            "subject": subject,
            "score": score,
            "total_questions": total_questions,
            "percentage": percentage,
            "completed_at": completed_at,
            "certificate_id": certificate_id
        }

        result_ref = results_collection.document()
        result_ref.set(result)

        certificate = {
            "certificate_id": certificate_id,
            "student_name": student_name,
            "student_id": student_id,
            "subject": subject,
            "score": score,
            "total_questions": total_questions,
            "percentage": percentage,
            "issued_at": completed_at
        }

        certificates_collection.document(certificate_id).set(certificate)

        return JsonResponse({
            "success": True,
            "message": "Quiz result and certificate saved successfully!",
            "result_id": result_ref.id,
            "student": {
                "name": student_name
            },
            "certificate": {
                "certificate_id": certificate_id,
                "subject": subject,
                "score": score,
                "total_questions": total_questions,
                "percentage": percentage,
                "issued_at": completed_at.strftime("%d %B %Y")
            }
        })

    except (ValueError, TypeError, json.JSONDecodeError):
        return JsonResponse({
            "success": False,
            "message": "Invalid result data."
        }, status=400)


# =========================================
# STUDENT PROFILE
# =========================================

def student_profile(request):
    student_id = request.session.get("student_id")

    if not student_id:
        return redirect("login")

    _, student = find_one(
        students_collection,
        {"student_id": student_id}
    )

    if not student:
        request.session.flush()
        return redirect("login")

    student.pop("password", None)
    student.pop("_document_id", None)

    results = get_records(
        results_collection,
        filters={"student_id": student_id},
        sort_field="completed_at",
        descending=True
    )

    certificates = get_records(
        certificates_collection,
        filters={"student_id": student_id},
        sort_field="issued_at",
        descending=True
    )

    response = render(request, "student-profile.html", {
        "student": student,
        "results": results,
        "certificates": certificates
    })

    response["Cache-Control"] = "no-store, no-cache, must-revalidate, max-age=0"
    response["Pragma"] = "no-cache"
    response["Expires"] = "0"

    return response


# =========================================
# STUDENT LOGOUT
# =========================================

def student_logout(request):
    request.session.flush()
    return redirect("home")
