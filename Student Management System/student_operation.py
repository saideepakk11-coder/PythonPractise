from student import Student
from file_handler import save_students, load_students

students = load_students()

class AgeError(Exception):
        pass
class MarksError(Exception):
    pass

def get_valid_student_id():
    
    while True:
        student_id = input("Enter Student ID: ").strip()        
        if not student_id:
            print("\n Student Id cannot be empty!\n")
            continue
        
        for student in students:
            if student.student_id == student_id:
                print("\nStudent Id already exists!\n")
                break
        else:
            return student_id
        
def get_valid_text(prompt):
    
    while True:
        text = input(prompt).strip()
        
        if not text:
            print("\n This field cannot be empty!\n")
            continue
        return text
        
            
def get_valid_age():
    while True:        
        try:
            age = int(input("Enter Age: "))
            
            if age <= 0 :
                raise AgeError("\n Age Must be greater than 0 !\n")
            
            return age
        
            
        except AgeError as e:
            print(e)
            
        except ValueError:
            print("\nPlease Enter a numerical value !\n")
            
def get_valid_year():
    while True:
        try:
        
            year = int(input("Enter Academic Year: "))
            
            if year not in (1,2,3,4):
                print("\n Please enter between 1 to 4\n")
                continue
            return year            
        except ValueError:
            print("\n Please Enter Numerical Value between 1 to 4 !\n")

def get_valid_marks():
    while True:
        try:
            marks = int(input("Enter marks: "))
            
            if marks < 0 or marks > 100:
                raise MarksError("\nPlease Enter Marks between 0 to 100 !\n")
            return marks
            
        except ValueError:
            print("\nPlease Enter Number Value !\n")
        except MarksError as e:
            print(e)
            
def get_valid_email(prompt):
    while True:
        email = input(prompt).strip()
        
        if not email:
            print("\nEmail cannot be empty!\n")
            continue
        
        if not email.endswith("@gmail.com") or email == "@gmail.com":
            print("\nPlease enter a valid Gmail address!\n")
            continue
            
        return email
    
    

def add_student():

    print("===============================================")
    
    student_id = get_valid_student_id()
    name = get_valid_text("Enter Name: ")
    age = get_valid_age()
    department = get_valid_text("Enter Department: ")
    year = get_valid_year()
    email = get_valid_email("Enter Email: ")
    marks = get_valid_marks()
    
    
            
    
    
    print("===============================================")
    
   
    
    student1 = Student(student_id,name,age,department,year,email,marks)
    
    students.append(student1)
    save_students(students)
    
    print("Student Added Successfully !")
    
    print("\n")
    student1.student_details()
    print("\n")


def view_students():
    
    if not students:
        print("\nNo Student Records Found !\n")
    else:
        for student in students:
            print("===============================================")
            student.student_details()
            print("===============================================")


def search_student():
    
    search_id = input("\nEnter Student ID: \n").strip()
    
    for student in students:
        if student.student_id == search_id:
            print("\nStudent Found !\n")
            student.student_details()
            break
    else:
        print("\nStudent Not Found !\n")
        
        
def update_student():
    
    search_id = input("\nEnter Student ID: \n").strip()
    
    for student in students:
        if student.student_id == search_id:
            
            print("\nStudent Found !\n")
            
            student.student_details()
            while True:
                try:
                    
                    print("1. Name \n 2. Age\n 3. Department\n 4.Academic Year\n 5. Email\n 6. Marks\n")
                    
                    choice = int(input("\nChoose a field to update: \n"))
                    
                    if choice not in range(1, 7):
                        print("\nPlease choose between 1 to 6!")
                        continue
                    break
                
                except ValueError:
                    print("\nPlease enter a numerical value!\n")
                
                        
            if choice == 1:
                student.name = get_valid_text("Enter New Name: ")
            elif choice == 2:
                student.age = get_valid_age()
            elif choice == 3:
                student.department = get_valid_text("Enter New Department: ")
            elif choice == 4:
                student.year = get_valid_year()
            elif choice == 5:
                student.email = get_valid_email("Enter New Email: ")
            elif choice == 6:
                student.marks = get_valid_marks()
                
            save_students(students)
            
            print("\nStudent Updated Successfully!\n")
            student.student_details()
            
            break
    
    else:
        print("\nStudent Not Found!\n")
    
    
  
                    
            
def delete_student():
    search_id = input("\nEnter Student Id: \n").strip()
    
    for student in students:
        if student.student_id == search_id:
            
            print("\n Student Found !\n")
            student.student_details()
            
            while True:
                
                status = input("Do you Want to delete the student ? (yes / no): ").strip().lower()
                            
                if status == "yes":
                    students.remove(student)
                    save_students(students)
                    print("\nStudent Removed Successfullyy\n")
                    break
                
                elif status == "no":
                    print("\nStudent Details not deleted..\n")
                    break
                else:
                    print("Please Enter 'yes' or 'no'")
            break
                
    else:
        print("\nStudent Not Found !!\n")