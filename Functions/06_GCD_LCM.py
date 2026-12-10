def gcd(first, second):
    result = 0
    for i in range(1, min(first,second)+1):
        if first % i == 0 and second % i ==0:
            result = i
    return result

def lcm(first, second):
    result = 0
    for i in range(max(first, second), first*second +1):
        if i % first == 0 and i % second == 0:
            result = i
            break
    return result

num1, num2 = map(int, input("Enter two numbers: ").split())

print("Greatest Common Divisor: ", gcd(num1,num2))
print("Least Common Multiplie: ",lcm(num1, num2))
    
            