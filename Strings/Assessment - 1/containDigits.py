text = input("Enter a string: ")

isDigits = True

for i in text:
    if i < "0" or i > "9":
        isDigits = False
        break

if isDigits:
    print("It contains only Diigits")
else:
    print("Contains other characters")
    