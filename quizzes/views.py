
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
# HOMEPAGE
# =========================================

def home(request):
    subjects = list(
        subjects_collection.find(
            {"active": True},
            {"_id": 0}
        ).sort("semester", 1)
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

        student = students_collection.find_one({
            "student_id": student_id
        })

        if not student:
            return JsonResponse({
                "success": False,
                "message": "Invalid Student ID or password."
            }, status=401)

        password_hash = student.get("password")

        if (
            not password_hash
            or not check_password(password, password_hash)
        ):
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

        # Name validation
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

        # Student ID validation
        if not re.fullmatch(r"[A-Za-z0-9_-]{3,20}", student_id):
            return JsonResponse({
                "success": False,
                "field": "student_id",
                "message": "Student ID must contain 3–20 valid characters."
            }, status=400)

        # Email validation
        try:
            validate_email(email)
        except ValidationError:
            return JsonResponse({
                "success": False,
                "field": "email",
                "message": "Enter a valid email address."
            }, status=400)

        # Password validation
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

        # Duplicate Student ID
        if students_collection.find_one({
            "student_id": student_id
        }):
            return JsonResponse({
                "success": False,
                "field": "student_id",
                "message": "This Student ID is already registered. Please login or set your password."
            }, status=400)

        # Duplicate email
        if students_collection.find_one({
            "email": email
        }):
            return JsonResponse({
                "success": False,
                "field": "email",
                "message": "This email address is already registered."
            }, status=400)

        # Save new student
        student = {
            "name": name,
            "student_id": student_id,
            "email": email,
            "password": make_password(password),
            "registered_at": datetime.now(timezone.utc)
        }

        students_collection.insert_one(student)

        # Create student session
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

        # Find existing student
        student = students_collection.find_one({
            "student_id": student_id,
            "email": email
        })

        if not student:
            return JsonResponse({
                "success": False,
                "message": "Student ID or registered email is incorrect."
            }, status=404)

        # Prevent password replacement
        if student.get("password"):
            return JsonResponse({
                "success": False,
                "message": "A password is already set. Please login."
            }, status=400)

        # Store secure password hash
        students_collection.update_one(
            {"_id": student["_id"]},
            {
                "$set": {
                    "password": make_password(password)
                }
            }
        )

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

    # Login required
    if not request.session.get("student_id"):
        return redirect("login")

    category = request.GET.get("category", "").strip()

    questions = list(
        questions_collection.find(
            {"subject": category},
            {"_id": 0}
        )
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

        student = students_collection.find_one(
            {"student_id": student_id},
            {"_id": 0, "password": 0}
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

        percentage = round(
            (score / total_questions) * 100,
            2
        )

        completed_at = datetime.now(timezone.utc)

        certificate_id = "QH-" + uuid.uuid4().hex[:12].upper()

        # Fetch student's name
        student_name = student["name"]

        # Save result in MongoDB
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

        result_insert = results_collection.insert_one(result)

        # Save certificate in MongoDB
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

        certificates_collection.insert_one(certificate)

        # Return ONLY student name for certificate
        return JsonResponse({
            "success": True,
            "message": "Quiz result and certificate saved successfully!",

            "result_id": str(result_insert.inserted_id),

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

    student = students_collection.find_one(
        {"student_id": student_id},
        {"_id": 0, "password": 0}
    )

    if not student:
        request.session.flush()
        return redirect("login")

    results = list(
        results_collection.find(
            {"student_id": student_id},
            {"_id": 0}
        ).sort("completed_at", -1)
    )

    certificates = list(
        certificates_collection.find(
            {"student_id": student_id},
            {"_id": 0}
        ).sort("issued_at", -1)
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
