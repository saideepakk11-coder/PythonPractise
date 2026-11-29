text = input("Enter a string: ")
count = 0
for i in text:
    if i not in "aeiouAEIOU":
        count += 1
print("Total Consonants: ", count )