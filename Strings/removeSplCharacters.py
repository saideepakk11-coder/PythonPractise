text = input("Enter a string: ")

result = ""

for i in text:
    if i.isalnum() or i == " ":
        result +=i
print("After removing special characters: ",result) 