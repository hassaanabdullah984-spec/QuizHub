# QuizHub - Online Quiz Management System



QuizHub is a web-based online quiz application developed using Django, Python, and MongoDB.



## Technologies Used



- Python

- Django

- MongoDB

- PyMongo

- HTML

- CSS

- JavaScript



## Features



- Student registration and login

- Subject selection

- Online quizzes

- Automatic quiz evaluation

- Result management

- Student result history

- Certificate generation

- Responsive user interface

- MongoDB database integration



## Project Structure



- `config/` - Django project configuration

- `quizzes/` - Main application

- `templates/` - HTML templates

- `static/` - CSS and JavaScript files

- `manage.py` - Django management utility

- `requirements.txt` - Required Python packages



## Local Setup



1\. Clone the repository.

2\. Create and activate a Python virtual environment.

3\. Install the required packages.

4\. Configure your `.env` file.

5\. Configure MongoDB connection.

6\. Run Django migrations.

7\. Start the development server.



## Environment Variables



Create a `.env` file containing:



```env

DJANGO\_SECRET\_KEY=your-secret-key

DEBUG=True

MONGODB\_URI=mongodb://localhost:27017/

DB\_NAME=QuizHubDB

```



## Run the Project



```bash

python manage.py migrate

python manage.py runserver

```



Open `http://127.0.0.1:8000/` in your browser.



## Developer



Hassaan Abdullah


