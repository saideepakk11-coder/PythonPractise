names = list(map(str, input("Enter names: ").split()))
marks = list(map(int, input("Enter marks: ").split()))

student = {}

for i in range(len(names)):
    student[names[i]] = marks[i]
    
print(student)
    