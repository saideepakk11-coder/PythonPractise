numbers = list(map(int, input("Enter numbers: ").split()))

least = numbers[0]
min_count = numbers.count(numbers[0])

for i in range(len(numbers)):
        current_count = numbers.count(numbers[i])
        
        if current_count < min_count :
            min_count = current_count
            least = numbers[i]
            
print(f"Least Frequent element is {least} : {min_count}")