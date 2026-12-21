import json
from student import Student


def save_students(students):
    with open("students.json", "w") as file:
        student_data = [student.to_dict() for student in students]
        json.dump(student_data, file, indent=4)
        
def load_students():
    students_list = []
    try: 
        with open("students.json", "r") as file:
            students_data = json.load(file)
            
            for student in students_data:
                student = Student(
                    student["student_id"],
                    student["name"],
                    student["age"],
                    student["department"],
                    student["year"],
                    student["email"],
                    student["marks"]
                )
                students_list.append(student)
    except FileNotFoundError:
        pass
        
    return students_list
            
    
    