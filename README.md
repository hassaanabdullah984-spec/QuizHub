QuizHub – Online Quiz Management System



QuizHub is a web-based online quiz application developed using Django, Python, and MongoDB.



Technologies Used



Python



Django



MongoDB



PyMongo



HTML



CSS



JavaScript



Features



Student registration and login



Subject selection



Online quizzes



Automatic quiz evaluation



Result management



Student result history



Certificate generation



Responsive user interface



MongoDB database integration



Project Structure



config/ – Django project configuration



quizzes/ – Main application



templates/ – HTML templates



static/ – CSS and JavaScript files



manage.py – Django management utility



requirements.txt – Required Python packages



Local Setup



Clone the repository.



Create and activate a Python virtual environment.



Install the required packages.



Configure your .env file.



Configure MongoDB connection.



Run Django migrations.



Start the development server.



Environment Variables



Create a .env file containing:



DJANGO\_SECRET\_KEY=your-secret-key

DEBUG=True

MONGODB\_URI=mongodb://localhost:27017/

DB\_NAME=QuizHubDB



Run the Project



python manage.py migrate

python manage.py runserver



Open http://127.0.0.1:8000/ in your browser.



Developer



Hassaan Abdullah

