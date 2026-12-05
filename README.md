
# Student Management System

## 1. Introduction
The Student Management System is a Python-based application developed using Flask and SQLite. It helps manage student records easily.

## 2. Technologies Used
- Python
- Flask Framework
- SQLite Database
- REST API
- HTML

## 3. Features
- Add student records
- View all students
- Search student by ID
- Update student information
- Delete student records
- Database integration
- Exception handling
- Error logging

## 4. Project Structure

Student-Management-System/
- app.py
- requirements.txt
- README.md

## 5. Installation

Install Python on your computer.

Install required libraries:

pip install -r requirements.txt

## 6. Run Application

Run the following command:

python app.py

The application runs at:

http://127.0.0.1:5000

## 7. API Endpoints

| Method | Endpoint | Operation |
|--------|----------|-----------|
| GET | / | Home |
| POST | /students | Add student |
| GET | /students | View students |
| GET | /students/1 | Search student |
| PUT | /students/1 | Update student |
| DELETE | /students/1 | Delete student |

## 8. Sample JSON

{
  "name": "Aditya",
  "email": "aditya@example.com",
  "course": "Computer Science"
}

## 9. Database

SQLite is used to store student information.

The database contains:
- Student ID
- Student Name
- Email
- Course

## 10. Error Handling and Logging

The application uses exception handling to manage database errors and invalid inputs.

Logging is used to record database errors in app.log.

## 11. Conclusion

The Student Management System provides a simple and efficient way to manage student records using Python, Flask and SQLite.
