# # Task 1
# file = open("student.txt", "w")
# file.write("Helloo... !\n My Name is Super Star Sai babu\n I am from behara College of engineering and technology\n From Computer Science and Engineering Department\n")
# file.close()

# file = open("student.txt", "r")
# print(file.read())
# file.close()

# # Task 2
# file = open("student.txt", "a+")
# file.write("Present i am in 3rd year\n I want to become a Full Stack Developer\n")
# file.close()

# # Task 3

# file = open("student.txt", "r")
# file.seek(0)
# print(file.read())
# file.seek(0)
# print(file.readline())
# file.seek(0)
# print(file.readlines())
# file.close()

# # Task 4

# file = open("student.txt", "r+")
# print(file.read())

# file.seek(0)

# file.write("Python Developer\n")

# file.seek(0)
# print(file.read())
# file.close()

# Task 5
with open("student.txt", "a+") as file:
    print(file.read())
    
    file.write("I am Learning Python File Handling")
    
    file.seek(0)
    
    print(file.read())
    
# Task 6

with open("student.txt", "r") as file:
    print(file.tell())
    
    print(file.read(10))
    
    print(file.tell())
    
    file.seek(5)
    
    print(file.read())