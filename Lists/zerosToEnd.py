numbers = list(map(int, input("Enter numbers: ").split()))

# nonZeroes = []
# zeros = []

# for i in range(len(numbers)):
#     if numbers[i] == 0:
#         zeros.append(numbers[i])
#     else:
#         nonZeroes.append(numbers[i])
        
# result = nonZeroes + zeros
# print(result)

# Simple Method -------
# result = []

# for i in numbers:
#     if i != 0:
#         result.append(i)
        
# result = result + [0] * numbers.count(0)
# print(result)

# Using List Comprehension -------

nonZeros = [i for i in numbers if i != 0]
zeros = [i for i in numbers if i == 0]

result = nonZeros + zeros

print(result)

        
        