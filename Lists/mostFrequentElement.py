numbers = list(map(int, input("Enter numbers: ").split()))

most = 0
max_count = 0


for i in range(len(numbers)):
    current_count = numbers.count(numbers[i])
        
    if current_count > max_count:
        max_count = current_count
        most = numbers[i]
        
print(f"Most Frequent element is {most}:{max_count}")
        