
// ======================================
// QUIZHUB AUTHENTICATION
// ======================================

// GET CSRF TOKEN
function getCookie(name) {
    let cookieValue = null;

    if (document.cookie) {
        const cookies = document.cookie.split(";");

        for (let cookie of cookies) {
            cookie = cookie.trim();

            if (cookie.startsWith(name + "=")) {
                cookieValue = decodeURIComponent(
                    cookie.substring(name.length + 1)
                );
                break;
            }
        }
    }

    return cookieValue;
}


// DISPLAY MESSAGE
function showMessage(message, success = false) {
    const messageBox = document.getElementById("formMessage");

    if (!messageBox) return;

    messageBox.textContent = message;
    messageBox.style.color = success ? "green" : "red";
}


// CLEAR ERRORS
function clearErrors() {
    document.querySelectorAll(".form-group small").forEach(function (item) {
        item.textContent = "";
    });

    showMessage("");
}


// DISPLAY FIELD ERROR
function showFieldError(fieldId, message) {
    const errorBox = document.getElementById(fieldId + "Error");

    if (errorBox) {
        errorBox.textContent = message;
    }
}


// SEND REQUEST TO DJANGO
async function sendAuthRequest(url, data, buttonId) {
    const button = document.getElementById(buttonId);

    try {
        button.disabled = true;
        button.textContent = "Please wait...";

        const response = await fetch(url, {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "X-CSRFToken": getCookie("csrftoken")
            },
            body: JSON.stringify(data)
        });

        const result = await response.json();

        if (!response.ok || !result.success) {
            if (result.field) {
                const fieldMap = {
                    student_id: "studentId",
                    confirm_password: "confirmPassword"
                };

                const errorId = fieldMap[result.field] || result.field;

                showFieldError(errorId, result.message);
            } else {
                showMessage(result.message || "Something went wrong.");
            }

            return;
        }

        showMessage(result.message, true);

        setTimeout(function () {
            window.location.href = result.redirect_url || "/";
        }, 1000);

    } catch (error) {
        showMessage("Unable to connect to the server. Please try again.");
    } finally {
        button.disabled = false;

        if (buttonId === "loginBtn") {
            button.textContent = "Login";
        } else if (buttonId === "signupBtn") {
            button.textContent = "Create Account";
        } else {
            button.textContent = "Set Password";
        }
    }
}


// ======================================
// LOGIN FORM
// ======================================

const loginForm = document.getElementById("loginForm");

if (loginForm) {
    loginForm.addEventListener("submit", function (event) {
        event.preventDefault();
        clearErrors();

        const studentId = document.getElementById("student_id").value.trim();
        const password = document.getElementById("password").value;

        if (!studentId || !password) {
            showMessage("Please enter your Student ID and password.");
            return;
        }

        sendAuthRequest("/login-student/", {
            student_id: studentId,
            password: password
        }, "loginBtn");
    });
}


// ======================================
// SIGNUP FORM
// ======================================

const signupForm = document.getElementById("signupForm");

if (signupForm) {
    signupForm.addEventListener("submit", function (event) {
        event.preventDefault();
        clearErrors();

        const name = document.getElementById("name").value.trim();
        const studentId = document.getElementById("student_id").value.trim();
        const email = document.getElementById("email").value.trim();
        const password = document.getElementById("password").value;
        const confirmPassword = document.getElementById("confirm_password").value;

        let valid = true;

        if (!/^[^\W\d_]+(?:[ '-][^\W\d_]+)*$/u.test(name) ||
            name.length < 3 || name.length > 60) {
            showFieldError("name", "Enter a valid name (3–60 characters).");
            valid = false;
        }

        if (!/^[A-Za-z0-9_-]{3,20}$/.test(studentId)) {
            showFieldError("studentId", "Student ID must contain 3–20 valid characters.");
            valid = false;
        }

        if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
            showFieldError("email", "Enter a valid email address.");
            valid = false;
        }

        if (password.length < 8) {
            showFieldError("password", "Password must contain at least 8 characters.");
            valid = false;
        }

        if (password !== confirmPassword) {
            showFieldError("confirmPassword", "Passwords do not match.");
            valid = false;
        }

        if (!valid) return;

        sendAuthRequest("/signup-student/", {
            name: name,
            student_id: studentId,
            email: email,
            password: password,
            confirm_password: confirmPassword
        }, "signupBtn");
    });
}


// ======================================
// SET PASSWORD FORM
// ======================================

const setPasswordForm = document.getElementById("setPasswordForm");

if (setPasswordForm) {
    setPasswordForm.addEventListener("submit", function (event) {
        event.preventDefault();
        clearErrors();

        const studentId = document.getElementById("student_id").value.trim();
        const email = document.getElementById("email").value.trim();
        const password = document.getElementById("password").value;
        const confirmPassword = document.getElementById("confirm_password").value;

        let valid = true;

        if (!studentId) {
            showFieldError("studentId", "Student ID is required.");
            valid = false;
        }

        if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
            showFieldError("email", "Enter a valid email address.");
            valid = false;
        }

        if (password.length < 8) {
            showFieldError("password", "Password must contain at least 8 characters.");
            valid = false;
        }

        if (password !== confirmPassword) {
            showFieldError("confirmPassword", "Passwords do not match.");
            valid = false;
        }

        if (!valid) return;

        sendAuthRequest("/activate-student/", {
            student_id: studentId,
            email: email,
            password: password,
            confirm_password: confirmPassword
        }, "setPasswordBtn");
    });
}
