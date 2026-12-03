numbers = list(map(int, input("Enter numbers: ").split()))

n = len(numbers)
majority = False
element = 0


for i in range(n):
    if numbers.count(numbers[i]) > n // 2:
        majority = True
        element= numbers[i]
        break

if majority:
    print("Majority element: ",element)
else:
    print("There is no majority Element !")