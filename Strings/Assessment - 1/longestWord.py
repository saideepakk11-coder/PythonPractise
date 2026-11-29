words = input("Enter a sentence: ").split()

longest = ""

for i in words:
    if len(i) > len(longest):
        longest = i 
print(longest)