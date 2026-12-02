class Rectangle:
    def __init__(self, length, width):

        self.__length = length
        self.__width = width

    def area(self):
        return self.__length * self.__width

    def __lt__(self, other):
        if isinstance(other, Rectangle):
            return self.area() < other.area()
        return NotImplemented


print("--- Enter Details for Rectangle 1 ---")
l1 = float(input("Enter length: "))
w1 = float(input("Enter width: "))
rect1 = Rectangle(l1, w1)

print("\n--- Enter Details for Rectangle 2 ---")
l2 = float(input("Enter length: "))
w2 = float(input("Enter width: "))
rect2 = Rectangle(l2, w2)

print(f"\nArea of Rectangle 1: {rect1.area()}")
print(f"Area of Rectangle 2: {rect2.area()}")

if rect1 < rect2:
    print("Rectangle 1 has a smaller area than Rectangle 2.")
elif rect2 < rect1:
    print("Rectangle 2 has a smaller area than Rectangle 1.")
else:
    print("Both rectangles have the exact same area.")
