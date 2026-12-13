# Personal Notes App – Cybersecurity Project

## Description

A simple Django web application where users can register, log in, create personal notes, search notes, and delete their own notes.

This project was developed for the Cyber Security Base course. It demonstrates five OWASP Top 10 (2021) security vulnerabilities and their fixes.

## Security Flaws

1. **A01 – Broken Access Control**
2. **A03 – Injection**
3. **A05 – Security Misconfiguration**
4. **A07 – Identification and Authentication Failures**
5. **A09 – Security Logging and Monitoring Failures**

The project includes vulnerable and fixed code examples, with the fixed versions active.

## Requirements

- Python 3
- Django (see `requirements.txt`)

## Installation

1. Clone the repository.

2. Create and activate a virtual environment.

3. Install dependencies:

   `pip install -r requirements.txt`

4. Apply migrations:

   `python3 manage.py migrate`

5. Start the development server:

   `python3 manage.py runserver`

6. Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/) in your browser.

## Screenshots

Before-and-after screenshots for all five security flaws are available in the `screenshots/` folder.
