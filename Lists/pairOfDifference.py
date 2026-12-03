numbers = list(map(int, input("Enter Numbers: ").split()))
target = int(input("Enter Target: "))

for i in range(len(numbers)):
    for j in range(i+1,len(numbers)):
        if abs(numbers[i] - numbers[j]) == target:
            print(f"Pair {i+1}: {numbers[i]}, {numbers[j]}")