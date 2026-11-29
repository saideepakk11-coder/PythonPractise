text1, text2 = input("enter two Strings: ").split()

isAnagram = True

if len(text1) != len(text2):
    isAnagram = False
else:
    for i in text1:
        if text1.count(i) != text2.count(i):
            isAnagram = False

if isAnagram:
    print("Both the Strings are Anagram")
else:
    print("Both the Strings are not Anagram")