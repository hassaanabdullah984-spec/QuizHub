
from django.contrib import admin
from django.urls import path
from quizzes import views

urlpatterns = [
    path("admin/", admin.site.urls),

    # Homepage
    path("", views.home, name="home"),

    # Authentication pages
    path("login/", views.login_page, name="login"),
    path("signup/", views.signup_page, name="signup"),
    path("set-password/", views.set_password_page, name="set_password"),

    # Authentication APIs
    path("login-student/", views.login_student, name="login_student"),
    path("signup-student/", views.signup_student, name="signup_student"),
    path("activate-student/", views.activate_existing_student, name="activate_student"),

    # Quiz
    path("quiz/", views.quiz_page, name="quiz_page"),
    path("save-quiz-result/", views.save_quiz_result, name="save_quiz_result"),

    # Student profile
    path("student-profile/", views.student_profile, name="student_profile"),
    path("logout/", views.student_logout, name="student_logout"),
]
