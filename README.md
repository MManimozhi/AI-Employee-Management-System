
# AI Employee Management System

## Project Overview
An AI-powered Employee Management System built using Python, Django, SQL, and Generative AI.

The application helps manage employee records and provides an AI assistant for employee-related questions.

## Features
- Add employee records
- View employee details
- Update employee information
- Delete employee records
- AI Employee Assistant
- Employee count and highest salary queries

## Technologies Used
- Python
- Django
- SQLite (database currently configured)
- Ollama
- Llama 3.2 1B

## AI Assistant
The AI assistant uses Ollama with the Llama 3.2 1B model.
It can answer general questions and retrieve selected employee information from the database.

## How to Run

1. Clone the repository.
2. Create and activate a virtual environment.
3. Install Django and the required Python packages.
4. Install Ollama and download the model:
   `ollama pull llama3.2:1b`
5. Run database migrations:
   `python manage.py migrate`
6. Start Django:
   `python manage.py runserver`
7. Open `http://127.0.0.1:8000/`
## Developer
Created as a beginner-level Python and Django project.
