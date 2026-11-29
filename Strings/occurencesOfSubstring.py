text = input("Enter a string: ")
sub = input("Enter a sub string: ")

# count = text.count(sub)

# print(f"{sub} occurs {count} times")

count = 0
i = 0
while i <= len(text) - len(sub):
    if text[i:i + len(sub)] == sub:
        count += 1
        i += len(sub)
    else:
        i +=1
print(f"{sub} occurs {count} times")
