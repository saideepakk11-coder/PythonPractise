import json

students = [
    {
        "student_id": 101,
        "name": "Sai Deepak",
        "age": 20,
        "department": "CSE",
        "marks": 85
    },
    {
        "student_id": 102,
        "name": "Rahul",
        "age": 21,
        "department": "ECE",
        "marks": 78
    },
    {
        "student_id": 103,
        "name": "Priya",
        "age": 20,
        "department": "IT",
        "marks": 92
    }
]

with open("students.json", "w") as file:
    json.dump(students, file, indent=4)
    
with open("students.json", "r") as file:
    data = json.load(file)


