# To find the first Non - Repeating Character
# text = input("Enter a string: ")

# count = 0 
# ch = " "

# for i in text:
#     if text.count(i) < 2:
#         ch = i
#         break
# print("First Non-Repeating Character: ", ch)

# To find the first Repeating Character

text = input("Enter a String: ")

count = 0
ch = " "

for i in text:
    if text.count(i) > 1:
        ch = i
        break
    
print("First Repeating Character: ", ch)
