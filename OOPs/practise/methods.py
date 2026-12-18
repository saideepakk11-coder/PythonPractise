# Instance method

class Student:
    def __init__(self, name, roll):
        self.name = name
        self.roll = roll
    
    def display_details(self):
        print(self.name)
        print(self.roll)

s = Student("sai", 40)
s.display_details()

# Class Method

class Student:
    
    college = "BCET"
    
    @classmethod
    def student_details(cls, name, study):
        cls.name = name
        cls.study = study
        
    @classmethod
    def change_college(cls, name):
        cls.college = name
        
    def display(self):
        print(self.name)
        print(self.study)
        print(self.college)
        
Ss = Student()
Ss.change_college("Behara")
Ss.student_details("Deepak", "CSE")
Ss.display()


# Static Method

class student:
    
    @staticmethod
    def details(name, roll):
        print("Name: ", name)
        print("Roll no: ", roll)
        
print(student.details("sai", 40))
