text = input("Enter a string: ")
sub = input("Enter a substring to find: ")

if sub in text:
    print(f"{sub} is present in the string")
else:
    print(f"{sub} is not present in the string")