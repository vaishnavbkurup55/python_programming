class Rectangle:
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def area(self):
        return self.length * self.breadth

    def perimeter(self):
        return 2 * (self.length + self.breadth)

   
    def __eq__(self, other):
        if isinstance(other, Rectangle):
            return self.area() == other.area()
        return NotImplemented

    def __lt__(self, other):
        if isinstance(other, Rectangle):
            return self.area() < other.area()
        return NotImplemented

    def __gt__(self, other):
        if isinstance(other, Rectangle):
            return self.area() > other.area()
        return NotImplemented



rect1 = Rectangle(10, 5)
rect2 = Rectangle(8, 6)

print(f"Rectangle 1 -> Area: {rect1.area()}, Perimeter: {rect1.perimeter()}")
print(f"Rectangle 2 -> Area: {rect2.area()}, Perimeter: {rect2.perimeter()}")

if rect1 > rect2:
    print("Rectangle 1 has a larger area than Rectangle 2.")
elif rect1 < rect2:
    print("Rectangle 1 has a smaller area than Rectangle 2.")
else:
    print("Both rectangles have the same area.")
