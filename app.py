
import asyncio
from flask import Flask, request, jsonify, render_template

from services import (
    get_all_students,
    create_student,
    update_student,
    delete_student,
    run_sequential,
    run_threaded,
    run_asyncio
)

from constants import INVALID_INPUT_MESSAGE

app = Flask(__name__)


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/students', methods=['GET'])
def get_students():
    """Return all student records."""
    return jsonify(get_all_students()), 200


@app.route('/students', methods=['POST'])
def add_student():
    """Add a new student."""
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": INVALID_INPUT_MESSAGE}), 400

    if 'name' not in data or 'mark' not in data:
        return jsonify({"error": INVALID_INPUT_MESSAGE}), 400

    try:
        student = create_student(data['name'], data['mark'])
        return jsonify(student), 201
    except ValueError as error:
        return jsonify({"error": str(error)}), 400


@app.route('/students/<int:student_id>', methods=['PUT'])
def edit_student(student_id):
    """Update an existing student."""
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": INVALID_INPUT_MESSAGE}), 400

    if 'name' not in data or 'mark' not in data:
        return jsonify({"error": INVALID_INPUT_MESSAGE}), 400

    try:
        student = update_student(student_id, data['name'], data['mark'])

        if student is None:
            return jsonify({"error": "Student not found"}), 404

        return jsonify(student), 200
    except ValueError as error:
        return jsonify({"error": str(error)}), 400


@app.route('/students/<int:student_id>', methods=['DELETE'])
def remove_student(student_id):
    """Delete an existing student."""
    if not delete_student(student_id):
        return jsonify({"error": "Student not found"}), 404

    return jsonify({"message": "Student deleted successfully"}), 200


@app.route('/process', methods=['GET'])
def process_jobs():
    """Process four independent jobs using different modes."""

    mode = request.args.get('mode', 'sequential').lower()

    if mode == 'sequential':
        results, elapsed_time = run_sequential()

    elif mode == 'threaded':
        results, elapsed_time = run_threaded()

    elif mode == 'asyncio':
        results, elapsed_time = asyncio.run(run_asyncio())

    else:
        return jsonify({
            "error": "Invalid mode. Use sequential, threaded, or asyncio."
        }), 400

    return jsonify({
        "mode": mode,
        "results": results,
        "elapsed_time_seconds": round(elapsed_time, 2)
    }), 200


if __name__ == '__main__':
    app.run(debug=True)
