list1 = [10, 20, 30, 40, 50]
list2 = [30, 40, 60, 70]

converted1 = set(list1)
converted2 = set(list2)

combined = converted1.difference(converted2)

result = sorted(combined)

print(result)