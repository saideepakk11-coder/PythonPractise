text = input("Enter a String: ")
ch, rp = input("Enter a character to place (old new): ").split()

result = text.replace(ch, rp)

# Using Loops
# result = ""

# for i in text:
#     if i == ch:
#         result += rp
#     else:
#         result +=i

print(result)