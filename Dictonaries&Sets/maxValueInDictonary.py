marks = {
    "Deepak": 85,
    "Rahul": 92,
    "Kiran": 78,
    "vasu":95,
    "Sai": 95
}

maximum = min(marks.values())

for key, value in marks.items():
    if value == maximum:
        print("Lowest Scorer: ",key)
        print("Marks: ",value)

