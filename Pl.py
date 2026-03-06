
class Polygon:
    def area(self):
        pass



class Square(Polygon):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side * self.side



class Rectangle(Polygon):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width



class Triangle(Polygon):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return 0.5 * self.base * self.height



s = Square(float(input("Enter side of square: ")))
r = Rectangle(float(input("Enter length of rectangle: ")), float(input("Enter width of rectangle: ")))
t = Triangle(float(input("Enter base of triangle: ")), float(input("Enter height of triangle: ")))

print("Area of square:", s.area())
print("Area of rectangle:", r.area())
print("Area of triangle:", t.area())
