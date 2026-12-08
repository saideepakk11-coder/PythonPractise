marks = {
    "Deepak": 85,
    "Rahul": 92,
    "Kiran": 78,
    "Sai": 95
}

result = sorted(marks.items(), key = lambda x:x[1])

sortedMarks = dict(result)
print(sortedMarks)