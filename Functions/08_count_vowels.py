def count_vowels(value):
    count = 0
    test = value.upper()
    
    for i in test:    
        if i in ("AEIOU"):
            count +=1 
            
    return count

str1 = input("Enter a string to count the vowels: ")

print("Number of vowels in the string: ", count_vowels(str1))