text = input("Enter a string: ")
sub = input("Enter a substring: ")

# result = text.count(sub)

# print(result)

count = 0
i = 0
while i <= len(text) - len(sub):
    if text[i:i + len(sub)] == sub:
        count += 1
        i += 1
    else:
        i += 1

print(count)
