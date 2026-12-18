def isAnagram(str1, str2):
    
    isAnagramm = False
    
    if len(str1) != len(str2):
        isAnagramm = False
    else:
        isAnagramm = True
        for i in str1:
            if str1.count(i) != str2.count(i):
                isAnagramm = False
                
    if isAnagramm:
        return "Both Strings are Anagrams"
    else:
        return "Both Strings are not Anagrams !"
    
string1, string2 = map(str, input("Enter Two Strings: ").split())

result = isAnagram(string1, string2)

print(result)