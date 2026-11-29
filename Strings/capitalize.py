words = input("Enter a sentence: ").split()

result = []

for i in words:
    result.append(i.capitalize())
print(" ".join(result))
