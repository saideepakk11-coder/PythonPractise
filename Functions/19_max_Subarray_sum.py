def max_Subarray_sum(numbers):
    max_sum = float('-inf')
    current_sum = 0
    max_sum = 0
    max_subarray = []
    subarray = []
    
    for i in range(len(numbers)):
        for j in range(i, len(numbers)):
            
            subarray = numbers[i:j+1]
            current_sum = sum(subarray)
            
            if current_sum > max_sum:
                max_sum = current_sum
                max_subarray = subarray.copy()
                
    print("Max Sub Array: ",max_subarray)
    print("Max Sum: ",max_sum)
    
list1 = list(map(int, input("Enter list elements: ").split()))

max_Subarray_sum(list1)