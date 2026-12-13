
/* ==========================================
   QUIZHUB - DJANGO + MONGODB QUIZ SYSTEM
========================================== */

// 1. GET QUESTIONS FROM DJANGO

const dataElement = document.getElementById("quiz-data");

const questions = dataElement
    ? JSON.parse(dataElement.textContent)
    : [];


// 2. GET HTML ELEMENTS

const quizTitle = document.getElementById("quizTitle");
const subjectName = document.getElementById("subjectName");
const questionCounter = document.getElementById("questionCounter");
const timerElement = document.getElementById("timer");

const progressText = document.getElementById("progressText");
const progressBar = document.getElementById("progressBar");

const questionText = document.getElementById("questionText");
const optionsContainer = document.getElementById("optionsContainer");

const submitBtn = document.getElementById("submitBtn");
const nextBtn = document.getElementById("nextBtn");
const feedback = document.getElementById("feedback");

const questionCard = document.getElementById("questionCard");
const quizResult = document.getElementById("quizResult");

const finalScore = document.getElementById("finalScore");
const finalPercentage = document.getElementById("finalPercentage");
const resultMessage = document.getElementById("resultMessage");

const certificateBtn = document.getElementById("certificateBtn");
const certificateSection = document.getElementById("certificateSection");
const printCertificateBtn = document.getElementById("printCertificateBtn");


// 3. QUIZ VARIABLES

const params = new URLSearchParams(window.location.search);

let selectedSubject = params.get("category") || "";

let currentQuestion = 0;
let score = 0;
let selectedAnswer = null;

let timeLeft = 300;
let timerInterval = null;

let quizFinished = false;
let resultSaved = false;
let savingResult = false;


// 4. GET DJANGO CSRF TOKEN

function getCookie(name) {

    let cookieValue = null;

    if (document.cookie && document.cookie !== "") {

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


// 5. START QUIZ

function startQuiz() {

    if (subjectName) {
        subjectName.textContent = selectedSubject;
    }

    if (!questions.length) {

        if (quizTitle) {
            quizTitle.textContent = "No Questions Available";
        }

        if (questionCard) questionCard.hidden = true;
        if (quizResult) quizResult.hidden = true;

        const noQuestions = document.getElementById("noQuestions");

        if (noQuestions) {
            noQuestions.hidden = false;
        } else if (questionText) {
            questionText.textContent =
                "No questions are available for this subject yet.";
        }

        if (submitBtn) submitBtn.hidden = true;
        if (nextBtn) nextBtn.hidden = true;

        if (timerElement) timerElement.textContent = "--:--";

        return;
    }

    if (quizTitle) {
        quizTitle.textContent = selectedSubject + " Quiz";
    }

    currentQuestion = 0;
    score = 0;
    selectedAnswer = null;
    timeLeft = 300;
    quizFinished = false;
    resultSaved = false;
    savingResult = false;

    if (quizResult) quizResult.hidden = true;
    if (certificateSection) certificateSection.hidden = true;
    if (questionCard) questionCard.hidden = false;

    updateTimerDisplay();
    loadQuestion();

    clearInterval(timerInterval);
    timerInterval = setInterval(updateTimer, 1000);
}


// 6. LOAD QUESTION

function loadQuestion() {

    if (quizFinished) return;

    const question = questions[currentQuestion];

    if (!question) {
        finishQuiz();
        return;
    }

    selectedAnswer = null;

    questionCounter.textContent =
        `${currentQuestion + 1} / ${questions.length}`;

    questionText.textContent = question.question;

    const progress = Math.round(
        (currentQuestion / questions.length) * 100
    );

    progressBar.style.width = progress + "%";
    progressText.textContent = progress + "% Completed";

    feedback.hidden = true;
    feedback.textContent = "";
    feedback.className = "answer-feedback";

    submitBtn.hidden = false;
    submitBtn.disabled = false;

    nextBtn.hidden = true;

    optionsContainer.innerHTML = "";

    const letters = ["A", "B", "C", "D"];

    question.options.forEach((option, index) => {

        const button = document.createElement("button");

        button.type = "button";
        button.className = "quiz-option";

        const letter = document.createElement("span");
        letter.className = "option-letter";
        letter.textContent = letters[index] || (index + 1);

        const optionText = document.createElement("span");
        optionText.textContent = option;

        button.appendChild(letter);
        button.appendChild(optionText);

        button.addEventListener("click", function () {

            if (submitBtn.disabled || quizFinished) return;

            selectedAnswer = index;

            document.querySelectorAll(".quiz-option").forEach(item => {
                item.classList.remove("selected");
            });

            button.classList.add("selected");

        });

        optionsContainer.appendChild(button);

    });

}


// 7. SUBMIT ANSWER

function submitAnswer() {

    if (selectedAnswer === null) {
        alert("Please select an answer first!");
        return;
    }

    const question = questions[currentQuestion];

    const correctIndex = typeof question.answer === "number"
        ? question.answer
        : question.options.findIndex(
            option => option === question.answer
        );

    const optionButtons =
        document.querySelectorAll(".quiz-option");

    optionButtons.forEach((button, index) => {

        button.disabled = true;

        if (index === correctIndex) {
            button.classList.add("correct");
        }

        if (
            index === selectedAnswer &&
            selectedAnswer !== correctIndex
        ) {
            button.classList.add("wrong");
        }

    });

    if (selectedAnswer === correctIndex) {

        score++;

        feedback.textContent =
            "Correct Answer! " + (question.explanation || "");

        feedback.className = "answer-feedback correct";

    } else {

        feedback.textContent =
            "Incorrect Answer. " + (question.explanation || "");

        feedback.className = "answer-feedback wrong";

    }

    feedback.hidden = false;

    submitBtn.hidden = true;
    nextBtn.hidden = false;

    const progress = Math.round(
        ((currentQuestion + 1) / questions.length) * 100
    );

    progressBar.style.width = progress + "%";
    progressText.textContent = progress + "% Completed";

}


// 8. NEXT QUESTION

function nextQuestion() {

    currentQuestion++;

    if (currentQuestion < questions.length) {
        loadQuestion();
    } else {
        finishQuiz();
    }

}


// 9. TIMER

function updateTimer() {

    if (quizFinished) return;

    timeLeft--;

    updateTimerDisplay();

    if (timeLeft <= 0) {

        clearInterval(timerInterval);

        alert("Time is over! Your quiz has been submitted.");

        finishQuiz();

    }

}


function updateTimerDisplay() {

    const minutes = Math.floor(timeLeft / 60);
    const seconds = timeLeft % 60;

    timerElement.textContent =
        String(minutes).padStart(2, "0") +
        ":" +
        String(seconds).padStart(2, "0");

    timerElement.style.color =
        timeLeft <= 60 ? "#dc2626" : "";

}


// 10. FINISH QUIZ

function finishQuiz() {

    if (quizFinished) return;

    quizFinished = true;

    clearInterval(timerInterval);

    questionCard.hidden = true;
    quizResult.hidden = false;

    const percentage = Math.round(
        (score / questions.length) * 100
    );

    finalScore.textContent =
        score + " / " + questions.length;

    finalPercentage.textContent =
        percentage + "%";

    if (percentage === 100) {

        resultMessage.textContent =
            "Excellent! You answered every question correctly. Outstanding work!";

    } else if (percentage >= 80) {

        resultMessage.textContent =
            "Amazing performance! You have a strong understanding of this subject.";

    } else if (percentage >= 50) {

        resultMessage.textContent =
            "Good effort! Keep practicing to improve your knowledge.";

    } else {

        resultMessage.textContent =
            "Keep learning! Review the subject and try again.";

    }

}


// 11. SAVE RESULT TO MONGODB

async function saveQuizResult() {

    if (resultSaved) return null;

    if (savingResult) return null;

    savingResult = true;

    try {

        const response = await fetch("/save-quiz-result/", {

            method: "POST",

            headers: {
                "Content-Type": "application/json",
                "X-CSRFToken": getCookie("csrftoken")
            },

            credentials: "same-origin",

            body: JSON.stringify({

                subject: selectedSubject,
                score: score,
                total_questions: questions.length

            })

        });

        const data = await response.json();

        if (!response.ok || !data.success) {

            throw new Error(
                data.message || "Could not save quiz result."
            );

        }

        resultSaved = true;

        console.log("MongoDB result saved:", data);

        return data;

    } catch (error) {

        console.error("Saving error:", error);

        alert(
            "Could not save your result to MongoDB.\n" +
            error.message +
            "\nPlease try again."
        );

        return null;

    } finally {

        savingResult = false;

    }

}


// 12. GENERATE CERTIFICATE

async function showCertificate() {

    if (!quizFinished) return;

    if (savingResult) {
        alert("Please wait. Your result is being saved.");
        return;
    }

    if (resultSaved) {
        alert("Your certificate has already been generated.");
        return;
    }

    certificateBtn.disabled = true;
    certificateBtn.textContent = "Generating Certificate...";

    const data = await saveQuizResult();

    certificateBtn.disabled = false;
    certificateBtn.textContent = "View Certificate";

    if (!data) return;

    // STUDENT NAME ONLY

    const student = data.student;
    const certificate = data.certificate;

    document.getElementById("certificateName").textContent =
        student.name;

    // QUIZ DETAILS

    document.getElementById("certificateSubject").textContent =
        certificate.subject;

    document.getElementById("certificateScore").textContent =
        certificate.score + " / " + certificate.total_questions;

    document.getElementById("certificatePercentage").textContent =
        certificate.percentage + "%";

    // CERTIFICATE ID

    document.getElementById("certificateId").textContent =
        certificate.certificate_id;

    // COMPLETION DATE

    document.getElementById("certificateDate").textContent =
        "Completed on: " + certificate.issued_at;

    // SHOW CERTIFICATE

    certificateSection.hidden = false;

    certificateSection.scrollIntoView({
        behavior: "smooth",
        block: "start"
    });

    alert("Your certificate has been generated successfully!");

}


// 13. PRINT CERTIFICATE

function printCertificate() {
    window.print();
}


// 14. BUTTON EVENTS

submitBtn.addEventListener("click", submitAnswer);
nextBtn.addEventListener("click", nextQuestion);
certificateBtn.addEventListener("click", showCertificate);
printCertificateBtn.addEventListener("click", printCertificate);


// 15. START AUTOMATICALLY

startQuiz();
