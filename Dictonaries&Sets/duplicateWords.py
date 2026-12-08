text = input("Enter sentence: ")

words = text.split()

frequency = {}

for i in words:
    if i in frequency:
        frequency[i] += 1
    else:
        frequency[i] = 1
        
for word in frequency:
    if frequency[word] > 1:
        print("Duplicate Words: ",word)