text = input("Enter a String: ")

reversed = text[::-1]

if text == reversed:
    print("It is a palindrome")
else:
    print("It is not a palindrome")