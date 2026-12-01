
"""Flask routes for the Student Management System."""

import asyncio
from time import perf_counter

from flask import Flask, jsonify, render_template, request

from services import (
    add_student,
    calculate_grade,
    delete_student,
    get_all_students,
    run_async,
    run_sequential,
    run_threaded,
    update_student,
)

app = Flask(__name__)


def read_student_data():
    """Read and validate JSON student data."""
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        raise ValueError("A JSON object is required.")

    if "name" not in data or "mark" not in data:
        raise ValueError("Both name and mark are required.")

    return data["name"], data["mark"]


@app.route("/")
def home():
    """Display the student management page."""
    return render_template("index.html")


@app.route("/students", methods=["GET"])
def list_students():
    """Return all students."""
    return jsonify(get_all_students()), 200


@app.route("/students", methods=["POST"])
def create_student():
    """Create a student."""
    try:
        name, mark = read_student_data()
        student = add_student(name, mark)
        return jsonify(student), 201
    except ValueError as error:
        return jsonify({"error": str(error)}), 400


@app.route("/students/<int:student_id>", methods=["PUT"])
def edit_student(student_id):
    """Update a student."""
    try:
        name, mark = read_student_data()
        student = update_student(student_id, name, mark)

        if student is None:
            return jsonify({"error": "Student not found."}), 404

        return jsonify(student), 200
    except ValueError as error:
        return jsonify({"error": str(error)}), 400


@app.route("/students/<int:student_id>", methods=["DELETE"])
def remove_student(student_id):
    """Delete a student."""
    if not delete_student(student_id):
        return jsonify({"error": "Student not found."}), 404

    return jsonify({"message": "Student deleted successfully."}), 200


@app.route("/grade")
def grade():
    """Calculate a grade from a mark query parameter."""
    try:
        mark = float(request.args.get("mark", ""))
        result = calculate_grade(mark)
        return jsonify({"mark": mark, "grade": result}), 200
    except (ValueError, TypeError):
        return jsonify({"error": "Enter a valid mark from 0 to 100."}), 400


@app.route("/process")
def process_jobs():
    """Compare sequential, threaded, and asynchronous processing."""
    mode = request.args.get("mode", "").lower()

    snapshot = {
        "id": 232,
        "name": "Sample Student",
        "mark": 85,
    }

    start = perf_counter()

    if mode == "sequential":
        results = run_sequential(snapshot)
    elif mode == "threaded":
        results = run_threaded(snapshot)
    elif mode == "async":
        results = asyncio.run(run_async(snapshot))
    else:
        return jsonify({
            "error": "Mode must be sequential, threaded, or async."
        }), 400

    elapsed = perf_counter() - start

    return jsonify({
        "mode": mode,
        "elapsed_seconds": round(elapsed, 3),
        "jobs_completed": len(results),
        "results": results,
    }), 200


if __name__ == "__main__":
    app.run(debug=True)
