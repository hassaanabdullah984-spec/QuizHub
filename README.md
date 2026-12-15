# QuizHub - Online Quiz Management System

QuizHub is a web-based online quiz management application developed using Python, Django, and Firebase Firestore.

## Technologies Used

- Python
- Django
- Firebase Firestore
- Firebase Admin SDK
- HTML
- CSS
- JavaScript
- SQLite (Django authentication and internal database)

## Features

- Student registration and login
- Student dashboard
- Subject selection
- Semester-wise subjects
- Online quizzes
- Automatic quiz evaluation
- Result management
- Student result history
- Certificate generation
- Responsive user interface
- Firebase Firestore database integration

## Database

QuizHub uses **Firebase Firestore** to store application data.

The following collections are used:

- `students` - Student information
- `subjects` - Academic subjects
- `questions` - Quiz questions
- `results` - Student quiz results
- `certificates` - Student certificates
- `users` - User records, if applicable

Django uses SQLite for its internal authentication and other framework-related data.

## Project Structure

```text
QuizHub/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── quizzes/
│   ├── firebase_db.py
│   ├── db.py
│   ├── views.py
│   ├── seed_subjects.py
│   ├── seed_questions.py
│   └── ...
│
├── templates/
├── static/
├── firebase-key.json
├── .env
├── .gitignore
├── requirements.txt
└── manage.py
```

## Local Installation

### 1. Clone the Repository

```bash
git clone https://github.com/hassaanabdullah984-spec/QuizHub.git
cd QuizHub
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Firebase

1. Create a Firebase project.
2. Enable Cloud Firestore.
3. Generate a Firebase service account key.
4. Save the downloaded JSON file as `firebase-key.json` in the project root.

Never upload this private key to GitHub.

### 5. Configure Environment Variables

Create a `.env` file in the project root:

```env
DEBUG=True
DJANGO_SECRET_KEY=your-generated-secret-key
```

Use a unique secret key for your project.

### 6. Run Django Migrations

```bash
python manage.py migrate
```

### 7. Start the Development Server

```bash
python manage.py runserver
```

Open:

http://127.0.0.1:8000/

## Firebase Data Setup

To populate the Firestore database with academic subjects:

```bash
python manage.py shell -c "from quizzes.seed_subjects import seed_subjects; seed_subjects()"
```

To populate quiz questions:

```bash
python manage.py shell -c "import quizzes.seed_questions"
```

## Security

- Keep `.env` private.
- Never upload `firebase-key.json` to GitHub.
- Use a secure Django secret key.
- Set `DEBUG=False` in production.
- Configure appropriate Firebase and application security rules.

## Developer

Hassaan Abdullah
