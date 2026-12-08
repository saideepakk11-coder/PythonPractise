text = input("Enter sentence: ")

words = text.split()

group = {}

for word in words:
    length = len(word)
    
    if length in group:
        group[length].append(word)
    else:
        group[length] = [word]
        
print(group)