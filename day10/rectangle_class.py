
class Rectangle:

    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

    def perimeter(self):
        return 2 * (self.length + self.width)

    def __str__(self):
        return f"Rectangle: Length = {self.length}, Width = {self.width}"

rect1 = Rectangle(10, 5)
rect2 = Rectangle(8, 4)

print(rect1)
print("Area:", rect1.area())
print("Perimeter:", rect1.perimeter())

print()

print(rect2)
print("Area:", rect2.area())
print("Perimeter:", rect2.perimeter())
