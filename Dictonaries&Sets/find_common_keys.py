dict1 = {
    "name": "Deepak",
    "age": 20,
    "city": "Vizag",
    "course": "CSE"
}

dict2 = {
    "name": "Rahul",
    "age": 20,
    "college": "BCET",
    "branch": "ECE"
}

for key in dict1:
    if key in dict2:
        print(key)