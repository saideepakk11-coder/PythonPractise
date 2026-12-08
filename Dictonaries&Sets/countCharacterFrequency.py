# To Count the Character Frequency
# text = input("Enter String: ")

# frequency = {}

# for char in text:
#     if char in frequency:
#         frequency[char] += 1
#     else:
#         frequency[char] = 1

# print(frequency)

# To Count the Words Frequency

text = input("Enter a sentence: ")

words = text.split()

frequency = {}

for char in words:
    if char in frequency:
        frequency[char] +=1
    else:
        frequency[char] = 1
print(frequency)