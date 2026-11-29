text1, text2 = input("Enter two strings: ").split()

isAnagram = True

if len(text1) != len(text2):
    isAnagram = False
else:
    for i in text1:
        if text1.count(i) != text2.count(i):
            isAnagram = False
            break
            
if isAnagram:
    print(f"{text1} and {text2} are Anagrams")
else:
    print(f"{text1} and {text2} are not Anagrams")
