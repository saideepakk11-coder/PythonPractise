class Employee:
    company = "ABC Technologies"
    
    def __init__(self, name, employee_id, salary):
        self.name = name
        self.employee_id = employee_id
        self.salary = salary
        
    def display_details(self):
        print("Name: ",self.name)
        print("Employee ID: ",self.employee_id)
        print("Salary: ",self.salary)
        print("Company: ",self.company)
        self.is_valid_salary(self.salary)
    
    @classmethod
    def change_company(cls):
        cls.company = "XYZ Technologies"
    
    @staticmethod
    def is_valid_salary (salary):
        if salary <= 0:
            print("Please Enter valid salary !")
        else:
            print("Your Salary is valid")
            
class Developer(Employee):    
    def __init__(self, name, employee_id, salary,programming_language):
        super().__init__(name, employee_id, salary)
        self.programming_language = programming_language
        
    def display_details(self):
        super().display_details()
        print("Programming Language: ", self.programming_language)
        

d = Developer("sai", 12345, 45000, "Python")
Employee.change_company()
d1 = Developer("Deepak", 78945, 50000, "Java")
d.display_details()
d1.display_details()
