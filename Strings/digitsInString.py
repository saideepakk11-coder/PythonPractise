text = input("Enter a string: ")

count = 0

for i in text:
    if i.isdigit():
        count+=1
print("Number of Digits: ",count)