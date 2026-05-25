from flask import Flask, request, jsonify

app = Flask(__name__)

students = [
    {"id": 1, "name": "Nitish", "course": "CSE"},
    {"id": 2, "name": "Rahul", "course": "ECE"}
]

# Home Route
@app.route('/')
def home():
    return "Student CRUD API Running"


# READ ALL
@app.route('/students', methods=['GET'])
def get_students():
    return jsonify(students)


# READ SINGLE
@app.route('/students/<int:id>', methods=['GET'])
def get_student(id):

    for student in students:
        if student['id'] == id:
            return jsonify(student)

    return jsonify({"message": "Student not found"}), 404


# CREATE
@app.route('/students', methods=['POST'])
def create_student():

    data = request.get_json()

    new_student = {
        "id": len(students) + 1,
        "name": data['name'],
        "course": data['course']
    }

    students.append(new_student)

    return jsonify({
        "message": "Student created",
        "student": new_student
    }), 201


# UPDATE
@app.route('/students/<int:id>', methods=['PUT'])
def update_student(id):

    data = request.get_json()

    for student in students:

        if student['id'] == id:

            student['name'] = data['name']
            student['course'] = data['course']

            return jsonify({
                "message": "Student updated",
                "student": student
            })

    return jsonify({"message": "Student not found"}), 404


# DELETE
@app.route('/students/<int:id>', methods=['DELETE'])
def delete_student(id):

    for student in students:

        if student['id'] == id:

            students.remove(student)

            return jsonify({
                "message": "Student deleted"
            })

    return jsonify({"message": "Student not found"}), 404


if __name__ == '__main__':
    app.run(debug=True)