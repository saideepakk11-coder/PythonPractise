text = input("Enter a sentence: ")
ch = input("Enter character to count its occurence: ")

count = 0

for i in text:
    if i == ch:
        count +=1
        
print("Total Number of Occurence :", count)