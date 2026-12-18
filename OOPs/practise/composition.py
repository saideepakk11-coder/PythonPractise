class Address():
    def __init__(self, city, state, pincode):
        self.city = city
        self.state = state
        self.pincode = pincode
    
    def display_address(self):
        print("Address Details: ")
        print("City: ",self.city)
        print("State: ",self.state)
        print("Pincode: ",self.pincode)
    
class Student():
    def __init__(self, name, roll_no, city, state, pincode):
        self.name = name
        self.roll_no = roll_no
        self.address = Address(city, state, pincode)
        
    def display_students(self):
        print("Student Name: ",self.name)
        print("Roll Number: ",self.roll_no)
        self.address.display_address()
        print("==============================")
        
num = int(input("Enter how many students you want to enter: "))

students = []
for i in range(num):
    print(f"Enter {i+1} student details")
    name = input("Enter your name: ")
    roll = int(input("Enter your Roll no: "))
    city = input("Enter City: ")
    state = input("Enter state: ")
    pin = int(input("Enter city pincode: "))
    print("==================================")
    
    students.append(Student(name,roll,city,state,pin))   


for i in students:
    i.display_students()