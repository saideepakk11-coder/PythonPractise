text1, text2 = input("Enter two strings: ").split()

# if text1.lower() == text2.lower():
if text1.upper() == text2.upper():
    print("Both are equal")
else:
    print("Both are not equal")