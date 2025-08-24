##6. Define a class Vector with attributes x and y. Overload the + operator to add
##two Vector objects. Implement the __add__() method and test it by adding
##two Vector instances.

class Vector:
    def __init__(self,x,y):
        self.x=x
        self.y=y

    def __str__(self):
        return f"{self.x},{self.y}"

    def __add__(self,other):
        return Vector(self.x+other.x,self.y+other.y)

vector1=Vector(2,4)
vector2=Vector(7,8)
vector3=vector1+vector2

print(vector1)
print(vector2)
print(vector3)

