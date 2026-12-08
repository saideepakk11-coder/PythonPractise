str1 = input("Enter first String: ")
str2 = input("Enter second String: ")

frequency1 = {}
frequency2 = {}

for char in str1:
    if char in frequency1:
        frequency1[char] +=1
    else:
        frequency1[char] = 1

for char in str2:
    if char in frequency2:
        frequency2[char] +=1
    else:
        frequency2[char] = 1

if frequency1 == frequency2:
    print("The Strings are Anagrams")
else:
    print("The Strings are not Anagrams")
