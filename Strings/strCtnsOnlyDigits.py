text = input("Enter a string: ")

if text.isdigit():
    print("It contains only Digits")
elif text.isalpha():
    print("It contains only Alphbets")
else:
    print("It contains mixed Characters")