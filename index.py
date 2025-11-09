class Polygon:
    def area(self):
        pass


class Triangle(Polygon):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return 0.5 * self.base * self.height


class Rectangle(Polygon):
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def area(self):
        return self.length * self.breadth


# Create objects
t = Triangle(10, 5)
r = Rectangle(6, 4)

# Print results
print("Triangle area:", t.area())
print("Rectangle area:", r.area())
