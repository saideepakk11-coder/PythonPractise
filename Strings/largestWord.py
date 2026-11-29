# To find the largest word in a sentence
# words = input("Enter a sentence: ").split()

# largest = ""

# for i in words:
#     if len(i) > len(largest):
#         largest = i
        
# print("Largest Word in the Sentence: ", largest)

# To find the smallest word in a sentence
words = input("Enter a sentence: ").split()

smallest = words[0]

for i in words:
    if len(i) < len(smallest):
        smallest = i
        
print("smallest Word in the Sentence: ", smallest)
    