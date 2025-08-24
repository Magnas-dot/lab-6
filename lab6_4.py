##4. Create a base class Shape with a method area(). Derive two classes
##Rectangle and Circle from Shape. Implement the area() method in both
##derived classes. Instantiate Rectangle and Circle, and demonstrate
##polymorphism by calling their area() methods.

import math
class shape:
    def area(self):
        return 0

class Rectangle(shape):
    def __init__(self,length,breadth):
        self.length=length
        self.breadth=breadth

    def area(self):
        return f"Area of rectangle is:{self.length*self.breadth}"

class Circle(shape):
    def __init__(self,radius):
        self.radius=radius

    def area(self):
        return f"Area of circle is:{math.pi*pow(self.radius,2):.2f}"

shapes=[Rectangle(4,5),Circle(5)]

for s in shapes:
    print(s.area())

    







    

    
