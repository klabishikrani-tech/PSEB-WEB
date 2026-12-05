class Rectangle:
    def __init__(self,length,width):
        self.length=length
        self.width=width

    def area(self):
        return self.length * self.width
    
    def perimeter(self):
        return 2 *(self.length + self.width)

    def square(self):
        return self.length==self.width
    
rectangle1 = Rectangle(10,4) 
rectangle2 = Rectangle(5,5)

print("Rectangle.1:")
print("area:",rectangle1.area())
print("perimeter:",rectangle1.perimeter())
print("square:",rectangle1.square())
print("Rectangle.2:")
print("area:",rectangle2.area())
print("perimeter:",rectangle2.perimeter())
print("square:",rectangle2.square())



    
