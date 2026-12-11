
from flask import Flask, request, jsonify

app = Flask(__name__)

# Temporary database (in-memory storage)
students = {
    1: {
        "id": 1,
        "name": "Arun",
        "age": 21,
        "course": "BCA"
    },
    2: {
        "id": 2,
        "name": "Priya",
        "age": 22,
        "course": "BBA"
    }
}


# 1. GET - Retrieve all students
@app.route('/students', methods=['GET'])
def get_students():
    return jsonify(list(students.values())), 200


# 2. GET - Retrieve a particular student
@app.route('/students/<int:student_id>', methods=['GET'])
def get_student(student_id):

    student = students.get(student_id)

    if student is None:
        return jsonify({"error": "Student not found"}), 404

    return jsonify(student), 200


# 3. POST - Create a new student
@app.route('/students', methods=['POST'])
def add_student():

    data = request.get_json(silent=True)

    if not data:
        return jsonify({"error": "JSON body is required"}), 400

    required_fields = ["name", "age", "course"]

    if not all(field in data for field in required_fields):
        return jsonify({"error": "Name, age and course are required"}), 400

    try:
        age = int(data["age"])
        if age <= 0:
            raise ValueError()
    except (ValueError, TypeError):
        return jsonify({"error": "Age must be a positive integer"}), 400

    new_id = max(students.keys(), default=0) + 1

    new_student = {
        "id": new_id,
        "name": data["name"],
        "age": age,
        "course": data["course"]
    }

    students[new_id] = new_student

    return jsonify(new_student), 201

#3.5 POST - Create Students in bulk
@app.route('/students/bulk', methods=['POST'])
def add_multiple_students():

    data = request.get_json(silent=True)

    if not isinstance(data, list) or not data:
        return jsonify({
            "error": "A non-empty JSON array is required"
        }), 400

    required_fields = ["name", "age", "course"]

    # Validate all records before inserting any
    for student in data:
        if not isinstance(student, dict):
            return jsonify({"error": "Each record must be an object"}), 400

        if not all(field in student for field in required_fields):
            return jsonify({"error": "All fields are required"}), 400

        if not isinstance(student["name"], str) or not student["name"].strip():
            return jsonify({"error": "Name must be a non-empty string"}), 400

        if not isinstance(student["course"], str) or not student["course"].strip():
            return jsonify({"error": "Course must be a non-empty string"}), 400

        try:
            age = int(student["age"])
            if age <= 0:
                raise ValueError()
        except (ValueError, TypeError):
            return jsonify({"error": "Age must be positive"}), 400

    # Insert all records
    created_students = []

    for student in data:
        new_id = max(students.keys(), default=0) + 1

        new_student = {
            "id": new_id,
            "name": student["name"].strip(),
            "age": int(student["age"]),
            "course": student["course"].strip()
        }

        students[new_id] = new_student
        created_students.append(new_student)

    return jsonify({
        "message": "Students created successfully",
        "count": len(created_students),
        "students": created_students
    }), 201


# 4. PUT - Completely update student details
@app.route('/students/<int:student_id>', methods=['PUT'])
def update_student(student_id):

    if student_id not in students:
        return jsonify({"error": "Student not found"}), 404

    data = request.get_json(silent=True)

    if not data:
        return jsonify({"error": "JSON body is required"}), 400

    required_fields = ["name", "age", "course"]

    if not all(field in data for field in required_fields):
        return jsonify({"error": "All fields are required for PUT"}), 400

    try:
        age = int(data["age"])
        if age <= 0:
            raise ValueError()
    except (ValueError, TypeError):
        return jsonify({"error": "Age must be a positive integer"}), 400

    students[student_id] = {
        "id": student_id,
        "name": data["name"],
        "age": age,
        "course": data["course"]
    }

    return jsonify(students[student_id]), 200


# 5. PATCH - Partially update student details
@app.route('/students/<int:student_id>', methods=['PATCH'])
def patch_student(student_id):

    if student_id not in students:
        return jsonify({"error": "Student not found"}), 404

    data = request.get_json(silent=True)

    if not isinstance(data, dict) or not data:
        return jsonify({"error": "Valid JSON body is required"}), 400

    allowed_fields = ["name", "age", "course"]

    if not all(field in allowed_fields for field in data):
        return jsonify({"error": "Invalid field provided"}), 400

    if "age" in data:
        try:
            age = int(data["age"])
            if age <= 0:
                raise ValueError()
            data["age"] = age
        except (ValueError, TypeError):
            return jsonify({"error": "Age must be a positive integer"}), 400

    students[student_id].update(data)

    return jsonify(students[student_id]), 200


# 6. DELETE - Delete a student
@app.route('/students/<int:student_id>', methods=['DELETE'])
def delete_student(student_id):

    if student_id not in students:
        return jsonify({"error": "Student not found"}), 404

    deleted_student = students.pop(student_id)

    return jsonify({
        "message": "Student deleted successfully",
        "deleted_student": deleted_student
    }), 200


# 7. HEAD - Retrieve headers without response body
@app.route('/students', methods=['HEAD'])
def head_students():
    return '', 200


# 8. OPTIONS - Check supported HTTP methods
@app.route('/students', methods=['OPTIONS'])
def options_students():
    response = jsonify({
        "message": "Supported HTTP methods"
    })
    response.headers['Allow'] = 'GET, HEAD, POST, OPTIONS'
    return response, 200


# Run the API server
if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)
