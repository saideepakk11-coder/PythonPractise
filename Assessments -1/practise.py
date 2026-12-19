num = int(input("Enter a number: "))

fact = 1
count = 0
for i in range(num, 0, -1):
    fact *= i
    count +=1

print("Count :", count)
print("Factor")