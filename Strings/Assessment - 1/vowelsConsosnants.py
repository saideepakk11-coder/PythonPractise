text = input("Enter a string: ")

vowelCount = 0
consoCount = 0

for i in text: 
    if i in "aeiouAEIOU":
        vowelCount += 1
    elif i !=" ":
        consoCount +=1
print(f"Vowels: {vowelCount}, Consonants: {consoCount}")