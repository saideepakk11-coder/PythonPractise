# To find the Longest Word 
# words = input("Enter a string: ").split()

# longest = ""

# for i in words:
#     if len(i) >= len(longest):
#         longest = i
        
# print(f"{longest} is the largest word in the sentence")

# To find the shortest word

words = input("Enter a string: ").split()

shortest = words[0]

for i in words:
    if len(i) < len(shortest):
        shortest = i
        
print(f"{shortest} is the Shortest word in the sentence")