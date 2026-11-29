text = input("Enter a string: ")

reversed = ""
for i in text:
    reversed = i + reversed
print("Revsersed String: ",reversed)