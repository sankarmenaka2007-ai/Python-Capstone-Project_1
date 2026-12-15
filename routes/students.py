import sqlite3
from flask import Blueprint, current_app, jsonify, request
from auth import require_api_key
from database import database_connection

students_bp = Blueprint("students", __name__)

def row_to_dict(row):
    return dict(row) if row else None

@students_bp.get("/students")
@require_api_key
def get_students():
    try:
        with database_connection(current_app.config["DATABASE"]) as connection:
            rows = connection.execute("SELECT * FROM students ORDER BY id").fetchall()
        return jsonify([row_to_dict(row) for row in rows]), 200
    except sqlite3.Error:
        current_app.logger.exception("Could not retrieve students")
        return jsonify({"error": "Database operation failed"}), 500

@students_bp.get("/students/<int:student_id>")
@require_api_key
def get_student(student_id):
    try:
        with database_connection(current_app.config["DATABASE"]) as connection:
            row = connection.execute(
                "SELECT * FROM students WHERE id = ?", (student_id,)
            ).fetchone()
        if row is None:
            return jsonify({"error": "Student not found"}), 404
        return jsonify(row_to_dict(row)), 200
    except sqlite3.Error:
        current_app.logger.exception("Could not retrieve student %s", student_id)
        return jsonify({"error": "Database operation failed"}), 500

@students_bp.post("/students")
@require_api_key
def create_student():
    data = request.get_json(silent=True) or {}
    name = str(data.get("name", "")).strip()
    email = str(data.get("email", "")).strip()
    course = str(data.get("course", "")).strip()

    if not all([name, email, course]):
        return jsonify({"error": "name, email, and course are required"}), 400
    if "@" not in email or "." not in email.split("@")[-1]:
        return jsonify({"error": "Enter a valid email address"}), 400

    try:
        with database_connection(current_app.config["DATABASE"]) as connection:
            cursor = connection.execute(
                "INSERT INTO students (name, email, course) VALUES (?, ?, ?)",
                (name, email, course)
            )
            student_id = cursor.lastrowid
        current_app.logger.info("Created student id=%s", student_id)
        return jsonify({
            "message": "Student created successfully",
            "student": {"id": student_id, "name": name, "email": email, "course": course}
        }), 201
    except sqlite3.IntegrityError:
        return jsonify({"error": "A student with this email already exists"}), 409
    except sqlite3.Error:
        current_app.logger.exception("Could not create student")
        return jsonify({"error": "Database operation failed"}), 500

@students_bp.put("/students/<int:student_id>")
@require_api_key
def update_student(student_id):
    data = request.get_json(silent=True) or {}
    allowed = {"name", "email", "course"}
    updates = {key: str(value).strip() for key, value in data.items()
               if key in allowed and str(value).strip()}
    if not updates:
        return jsonify({"error": "Provide at least one valid field to update"}), 400

    try:
        with database_connection(current_app.config["DATABASE"]) as connection:
            existing = connection.execute(
                "SELECT id FROM students WHERE id = ?", (student_id,)
            ).fetchone()
            if existing is None:
                return jsonify({"error": "Student not found"}), 404
            assignments = ", ".join(f"{key} = ?" for key in updates)
            values = list(updates.values()) + [student_id]
            connection.execute(
                f"UPDATE students SET {assignments} WHERE id = ?", values
            )
            row = connection.execute(
                "SELECT * FROM students WHERE id = ?", (student_id,)
            ).fetchone()
        return jsonify({"message": "Student updated successfully",
                        "student": row_to_dict(row)}), 200
    except sqlite3.IntegrityError:
        return jsonify({"error": "Email already belongs to another student"}), 409
    except sqlite3.Error:
        current_app.logger.exception("Could not update student %s", student_id)
        return jsonify({"error": "Database operation failed"}), 500

@students_bp.delete("/students/<int:student_id>")
@require_api_key
def delete_student(student_id):
    try:
        with database_connection(current_app.config["DATABASE"]) as connection:
            cursor = connection.execute(
                "DELETE FROM students WHERE id = ?", (student_id,)
            )
            if cursor.rowcount == 0:
                return jsonify({"error": "Student not found"}), 404
        current_app.logger.info("Deleted student id=%s", student_id)
        return jsonify({"message": "Student deleted successfully"}), 200
    except sqlite3.Error:
        current_app.logger.exception("Could not delete student %s", student_id)
        return jsonify({"error": "Database operation failed"}), 500
