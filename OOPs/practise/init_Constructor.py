class car():
    wheels = 4
    
    # This function calls immediately after creating an object.
    def __init__(self,name, color,price):
        self.name = name
        self.color = color
        self.price = price
    
    # Self keyword is used to declare the function itself
    def display(self):
        print("Name: ", self.name)
        print("Color: ", self.color)
        print("Price: ", self.price)
        print("Wheels: ", self.wheels)
        print("========================")
        
        
c1 = car("BMW", "Red", "1cr")
c1.display()

car2 = car("Audi", "Black", "50 Lakhs")
car2.display()