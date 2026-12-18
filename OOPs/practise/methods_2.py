class Student:
    college = "BCET"
    
    def __init__(self, name, roll, marks):
        self.name = name
        self.roll = roll
        self.marks = marks
    
    def display_details(self):
        print("Student name: ", self.name)
        print("Roll no: ", self.roll)
        print("Marks: ", self.marks)
        print("College: ", self.college)
    
    @classmethod
    def change_college(cls, college):
        cls.college = college
    
    @staticmethod
    def check_pass(marks):
        if marks >= 40:
            return "pass"
        else:
            return "Fail !"
        
    
s1 = Student("deepak", 30, 89)
s2 = Student("Sai", 35, 95)

s1.display_details()
s2.display_details()

Student.change_college("ABC Engineering College")

s1.display_details()

print(Student.check_pass(85))
print(Student.check_pass(32))
        