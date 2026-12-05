
from flask import Flask, request, jsonify, render_template_string
import sqlite3
import logging

app = Flask(__name__)
DATABASE = "students.db"

# Logging configuration
logging.basicConfig(
    filename="app.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Database connection
def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

# Create database
def create_table():
    try:
        conn = get_db()
        conn.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                course TEXT NOT NULL
            )
        """)
        conn.commit()
        conn.close()
    except sqlite3.Error as e:
        logging.error(str(e))

# Home page
@app.route("/")
def home():
    return """
    <h1>Student Management System</h1>
    <h3>Manage Student Records Easily</h3>
    <p>Available API: /students</p>
    <p>Use GET, POST, PUT and DELETE methods.</p>
    """

# Add student
@app.route("/students", methods=["POST"])
def add_student():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Valid JSON required"}), 400

    name = data.get("name")
    email = data.get("email")
    course = data.get("course")

    if not all(isinstance(x, str) and x.strip()
               for x in [name, email, course]):
        return jsonify({"error": "All fields are required"}), 400

    try:
        conn = get_db()
        cursor = conn.execute(
            "INSERT INTO students (name,email,course) VALUES (?,?,?)",
            (name.strip(), email.strip(), course.strip())
        )
        conn.commit()
        student_id = cursor.lastrowid
        conn.close()

        return jsonify({
            "message": "Student added successfully",
            "id": student_id
        }), 201

    except sqlite3.IntegrityError:
        return jsonify({"error": "Email already exists"}), 409
    except sqlite3.Error as e:
        logging.error(str(e))
        return jsonify({"error": "Database error"}), 500

# View all students
@app.route("/students", methods=["GET"])
def get_students():
    try:
        conn = get_db()
        students = conn.execute(
            "SELECT * FROM students"
        ).fetchall()
        conn.close()

        return jsonify([dict(s) for s in students]), 200
    except sqlite3.Error as e:
        logging.error(str(e))
        return jsonify({"error": "Database error"}), 500

# Search student
@app.route("/students/<int:id>", methods=["GET"])
def search_student(id):
    conn = get_db()
    student = conn.execute(
        "SELECT * FROM students WHERE id=?", (id,)
    ).fetchone()
    conn.close()

    if student is None:
        return jsonify({"error": "Student not found"}), 404

    return jsonify(dict(student)), 200

# Update student
@app.route("/students/<int:id>", methods=["PUT"])
def update_student(id):
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Valid JSON required"}), 400

    name = data.get("name")
    email = data.get("email")
    course = data.get("course")

    if not all(isinstance(x, str) and x.strip()
               for x in [name, email, course]):
        return jsonify({"error": "All fields required"}), 400

    try:
        conn = get_db()
        cursor = conn.execute("""
            UPDATE students
            SET name=?, email=?, course=?
            WHERE id=?
        """, (name.strip(), email.strip(), course.strip(), id))
        conn.commit()
        conn.close()

        if cursor.rowcount == 0:
            return jsonify({"error": "Student not found"}), 404

        return jsonify({"message": "Student updated successfully"})
    except sqlite3.IntegrityError:
        return jsonify({"error": "Email already exists"}), 409
    except sqlite3.Error as e:
        logging.error(str(e))
        return jsonify({"error": "Database error"}), 500

# Delete student
@app.route("/students/<int:id>", methods=["DELETE"])
def delete_student(id):
    try:
        conn = get_db()
        cursor = conn.execute(
            "DELETE FROM students WHERE id=?", (id,)
        )
        conn.commit()
        conn.close()

        if cursor.rowcount == 0:
            return jsonify({"error": "Student not found"}), 404

        return jsonify({"message": "Student deleted successfully"})
    except sqlite3.Error as e:
        logging.error(str(e))
        return jsonify({"error": "Database error"}), 500

# Start application

create_table()

if __name__ == "__main__":
    app.run(debug=False)
    
      
