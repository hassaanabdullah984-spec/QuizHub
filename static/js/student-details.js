
// =========================================
// QUIZHUB STUDENT REGISTRATION VALIDATION
// =========================================

const studentForm = document.getElementById("studentForm");

const nameInput = document.getElementById("name");
const studentIdInput = document.getElementById("student_id");
const emailInput = document.getElementById("email");

const registerBtn = document.getElementById("registerBtn");
const formMessage = document.getElementById("formMessage");

// Get selected subject from URL
const urlParams = new URLSearchParams(window.location.search);
const selectedCategory = urlParams.get("category");

// CSRF TOKEN
function getCookie(name) {
    let value = null;

    if (document.cookie) {
        const cookies = document.cookie.split(";");

        for (let cookie of cookies) {
            cookie = cookie.trim();

            if (cookie.startsWith(name + "=")) {
                value = decodeURIComponent(
                    cookie.substring(name.length + 1)
                );
                break;
            }
        }
    }

    return value;
}

// SHOW VALIDATION MESSAGE
function showValidation(input, errorId, successId, message) {
    const error = document.getElementById(errorId);
    const success = document.getElementById(successId);

    if (message) {
        input.classList.add("invalid");
        input.classList.remove("valid");

        error.textContent = message;
        success.textContent = "";

        return false;
    }

    input.classList.remove("invalid");
    input.classList.add("valid");

    error.textContent = "";
    success.textContent = "✓ Valid";

    return true;
}

// VALIDATE NAME
function validateName() {
    const name = nameInput.value.trim();

    if (!name) {
        return showValidation(
            nameInput,
            "nameError",
            "nameSuccess",
            "Full name is required."
        );
    }

    if (!/^[\p{L}]+(?:[ '-][\p{L}]+)*$/u.test(name)) {
        return showValidation(
            nameInput,
            "nameError",
            "nameSuccess",
            "Enter a valid name using letters, spaces, hyphens or apostrophes."
        );
    }

    if (name.length < 3 || name.length > 60) {
        return showValidation(
            nameInput,
            "nameError",
            "nameSuccess",
            "Name must contain 3 to 60 characters."
        );
    }

    return showValidation(
        nameInput,
        "nameError",
        "nameSuccess",
        ""
    );
}

// VALIDATE STUDENT ID
function validateStudentId() {
    const studentId = studentIdInput.value.trim();

    if (!studentId) {
        return showValidation(
            studentIdInput,
            "studentIdError",
            "studentIdSuccess",
            "Student ID is required."
        );
    }

    if (!/^[A-Za-z0-9_-]{3,20}$/.test(studentId)) {
        return showValidation(
            studentIdInput,
            "studentIdError",
            "studentIdSuccess",
            "Use 3–20 letters, numbers, hyphens or underscores."
        );
    }

    return showValidation(
        studentIdInput,
        "studentIdError",
        "studentIdSuccess",
        ""
    );
}

// VALIDATE EMAIL
function validateEmail() {
    const email = emailInput.value.trim();

    const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

    if (!email) {
        return showValidation(
            emailInput,
            "emailError",
            "emailSuccess",
            "Email address is required."
        );
    }

    if (!emailPattern.test(email) || email.length > 254) {
        return showValidation(
            emailInput,
            "emailError",
            "emailSuccess",
            "Enter a valid email address."
        );
    }

    return showValidation(
        emailInput,
        "emailError",
        "emailSuccess",
        ""
    );
}

// LIVE VALIDATION
nameInput.addEventListener("input", validateName);
studentIdInput.addEventListener("input", validateStudentId);
emailInput.addEventListener("input", validateEmail);

// REGISTER STUDENT
studentForm.addEventListener("submit", async function(event) {
    event.preventDefault();

    formMessage.textContent = "";
    formMessage.style.color = "#dc2626";

    const nameValid = validateName();
    const idValid = validateStudentId();
    const emailValid = validateEmail();

    if (!nameValid || !idValid || !emailValid) {
        formMessage.textContent =
            "Please correct all errors before continuing.";
        return;
    }

    registerBtn.disabled = true;
    registerBtn.textContent = "Registering...";

    try {
        const response = await fetch("/register-student/", {
            method: "POST",

            headers: {
                "Content-Type": "application/json",
                "X-CSRFToken": getCookie("csrftoken")
            },

            credentials: "same-origin",

            body: JSON.stringify({
                name: nameInput.value.trim(),
                student_id: studentIdInput.value.trim(),
                email: emailInput.value.trim()
            })
        });

        const data = await response.json();

        if (!response.ok || !data.success) {

            if (data.field === "name") {
                showValidation(
                    nameInput,
                    "nameError",
                    "nameSuccess",
                    data.message
                );
            }

            if (data.field === "student_id") {
                showValidation(
                    studentIdInput,
                    "studentIdError",
                    "studentIdSuccess",
                    data.message
                );
            }

            if (data.field === "email") {
                showValidation(
                    emailInput,
                    "emailError",
                    "emailSuccess",
                    data.message
                );
            }

            throw new Error(data.message || "Registration failed.");
        }

        formMessage.style.color = "#16a34a";
        formMessage.textContent =
            "Registration successful! Opening your quiz...";

        // REDIRECT TO SELECTED QUIZ
        setTimeout(function() {

            if (selectedCategory) {
                const quizUrl = new URL("/quiz/", window.location.origin);

                quizUrl.searchParams.set("category", selectedCategory);

                window.location.href = quizUrl.toString();

            } else {
                window.location.href = "/";
            }

        }, 1200);

    } catch (error) {

        formMessage.style.color = "#dc2626";
        formMessage.textContent = error.message;

    } finally {

        registerBtn.disabled = false;
        registerBtn.textContent = "Register & Continue";

    }
});
