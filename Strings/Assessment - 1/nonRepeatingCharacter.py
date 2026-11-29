text = input("Enter a string: ")

result = ""

for i in text:
    if text.count(i) < 2:
        result = i
        break
print(result)