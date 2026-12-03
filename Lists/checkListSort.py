numbers = list(map(int, input("Enter numbers: ").split()))

isSorted = True

for i in range(len(numbers) - 1):
    if numbers[i] > numbers[i+1]:
        isSorted = False
        break
    
if isSorted:
    print("The list is sorted")
else:
    print("The list is not sorted !!")