from flask import Flask, jsonify, request, abort
from flask_cors import CORS
from datetime import datetime
import json
import os

app = Flask(__name__)
CORS(app)
DATA_FILE = "courses.json"

# --- DATA PERSISTENCE HELPERS ---


def load_courses():
    """Reads the JSON file and returns the list of courses."""
    if not os.path.exists(DATA_FILE):
        # Create the file with an empty list if it doesn't exist
        save_courses([])
        return []
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        # Handle cases where file might be corrupted or unreadable
        return []


def save_courses(courses):
    """Writes the list of courses back to the JSON file."""
    try:
        with open(DATA_FILE, "w") as f:
            json.dump(courses, f, indent=4)
    except IOError:
        abort(500, description="Internal server error: Could not write to data file.")


# --- VALIDATION HELPERS ---


def validate_course_data(data):
    """Ensures all required fields are present and valid."""
    required_fields = ["name", "description", "target_date", "status"]
    valid_statuses = ["Not Started", "In Progress", "Completed"]

    # Check for missing fields
    for field in required_fields:
        if field not in data or not str(data[field]).strip():
            abort(400, description=f"Missing or empty required field: {field}")

    # Check for valid status
    if data["status"] not in valid_statuses:
        abort(
            400,
            description=f"Invalid status. Must be one of: {', '.join(valid_statuses)}",
        )


# --- REST API ENDPOINTS ---


@app.route("/api/courses", methods=["GET"])
def get_courses():
    """Retrieve all courses."""
    courses = load_courses()
    return jsonify(courses), 200


@app.route("/api/courses/<int:course_id>", methods=["GET"])
def get_course(course_id):
    """Retrieve a specific course by ID."""
    courses = load_courses()
    course = next((c for c in courses if c["id"] == course_id), None)

    if course is None:
        abort(404, description="Course not found")

    return jsonify(course), 200


@app.route("/api/courses", methods=["POST"])
def add_course():
    """Add a new course with an auto-generated ID and timestamp."""
    if not request.json:
        abort(400, description="Request body must be JSON")

    data = request.json
    validate_course_data(data)

    courses = load_courses()

    # Auto-generate ID (Max ID + 1)
    new_id = max([c["id"] for c in courses], default=0) + 1

    new_course = {
        "id": new_id,
        "name": data["name"],
        "description": data["description"],
        "target_date": data["target_date"],
        "status": data["status"],
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }

    courses.append(new_course)
    save_courses(courses)

    return jsonify(new_course), 201


@app.route("/api/courses/<int:course_id>", methods=["PUT"])
def update_course(course_id):
    """Update an existing course's details."""
    if not request.json:
        abort(400, description="Request body must be JSON")

    courses = load_courses()
    course = next((c for c in courses if c["id"] == course_id), None)

    if course is None:
        abort(404, description="Course not found")

    data = request.json
    validate_course_data(data)

    # Update the dictionary values
    course["name"] = data["name"]
    course["description"] = data["description"]
    course["target_date"] = data["target_date"]
    course["status"] = data["status"]

    save_courses(courses)
    return jsonify(course), 200


@app.route("/api/courses/<int:course_id>", methods=["DELETE"])
def delete_course(course_id):
    """Remove a course from the list."""
    courses = load_courses()
    course = next((c for c in courses if c["id"] == course_id), None)

    if course is None:
        abort(404, description="Course not found")

    # Filter out the course with the matching ID
    updated_courses = [c for c in courses if c["id"] != course_id]
    save_courses(updated_courses)

    return jsonify({"message": "Course deleted successfully"}), 200


@app.route("/api/courses/stats", methods=["GET"])
def get_course_stats():
    """Returns total count and counts per status."""
    courses = load_courses()

    # Initialize our statistics dictionary
    stats = {
        "total_courses": len(courses),
        "by_status": {"Not Started": 0, "In Progress": 0, "Completed": 0},
    }

    # Count the status occurrences
    for course in courses:
        status = course.get("status")
        if status in stats["by_status"]:
            stats["by_status"][status] += 1

    return jsonify(stats), 200


# --- ERROR HANDLERS ---


@app.errorhandler(400)
def bad_request(e):
    return jsonify(error=str(e.description)), 400


@app.errorhandler(404)
def not_found(e):
    return jsonify(error=str(e.description)), 404


@app.errorhandler(500)
def internal_error(e):
    return jsonify(error=str(e.description)), 500


if __name__ == "__main__":
    # Initialize the data file on startup
    if not os.path.exists(DATA_FILE):
        save_courses([])

    app.run(debug=True)
