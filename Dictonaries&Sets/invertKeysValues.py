# student = {
#     "Deepak": 20,
#     "Rahul": 20,
#     "Kiran": 19,
# }

# inverted = {}

# for key, value in student.items():
#     inverted[value] = key

# print(inverted)

student = {
    "Deepak": 20,
    "Rahul": 20,
    "Kiran": 19,
    "Sai":20
}

inverted = {}

for key, value in student.items():
    if value in inverted:
        inverted[value].append(key)
    else:
        inverted[value] = [key]
        
print(inverted)