def reverse_string(value):
    # Method - 1 (using slicing)
    # return value[::-1]
    
    # Method - 2 (using loops)
    # reversed_str = ""
    # for i in value:
    #     reversed_str = i + reversed_str
    # return reversed_str
    
    # Method - 3 (using Join() )
    return "".join(reversed(value))


value = input("Enter a string: ")

print("Reversed String: ",reverse_string(value))