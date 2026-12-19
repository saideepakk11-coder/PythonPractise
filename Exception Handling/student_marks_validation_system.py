class InvalidMarks(Exception):
    pass

try:
    name = input("Enter your name: ")
    marks = int(input("Enter marks: "))
    
    if marks < 0 or marks > 100:
        raise InvalidMarks("Please Enter valid marks !")
    
    print("Name: ",name)
    print("Marks: ",marks)
    
except ValueError:
    print("Please enter in numbers")

except InvalidMarks as e:
    print(e)

else:
    print("Marks verified successfully !")

finally:
    print("Verification completed !")