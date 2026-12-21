class Student():
    
    def __init__(self, student_id, name, age, department, year, email, marks):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.department = department
        self.year = year
        self.email = email
        self.marks = marks
        
    def student_details(self):
        print("Student ID : ",self.student_id)
        print("Name: ",self.name)
        print("Age : ",self.age)
        print("Department: ",self.department)
        print("Year: ", self.year)
        print("Email: ", self.email)
        print("Marks: ", self.marks)
        
    def to_dict(self):
        return {
            "student_id" : self.student_id,
            "name": self.name,
            "age" : self.age,
            "department" : self.department,
            "year" : self.year,
            "email" : self.email,
            "marks" : self.marks
        }
        
student1 = Student(123, "sai", 20, "CSE", 2026, "sai@gmail.com", 75)
student1.student_details()