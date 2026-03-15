import math
class Triangle:
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c

    def perimeter(self):
        return self.a + self.b + self.c
    
    def area(self):
        if self.a + self.b <= self.c or self.a + self.c <= self.b or self.b + self.c <= self.a:
            return 0

        p = self.perimeter() / 2
        return math.sqrt(p * (p - self.a) * (p - self.b) * (p - self.c))

class Rectangle:
    def __init__(self, a, b):
        self.a = a
        self.b = b
    
    def perimeter(self):
        return 2 * (self.a + self.b)
    
    def area(self):
        return self.a * self.b
    

class Circle:
    def __init__(self, r):
        self.r = r

    def perimeter(self):
        return 2 * math.pi * self.r
    
    def area(self):
        return math.pi * self.r ** 2

class Parallelogram:
    def __init__(self, a , b ,h):
        self.a = a
        self.b = b
        self.h = h
    
    def perimeter(self):
        return 2 * (self.a + self.b)
    
    def area(self):
        return self.a * self.h
    
class Trapeze:
    def __init__(self, a, b, c, d):
        self.a = a
        self.b = b
        self.c = c
        self.d = d

    def perimeter(self):
        return self.a + self.b + self.c + self.d
    
    def area(self):
        return(self.a + self.b) / 2

figures = []
with open("input01.txt") as f:
    for line in f:
        parts = line.split()
        name = parts[0]
        nums = list(map(float, parts [1:]))

        if name == "Triangle":
            figures.append(Triangle(*nums))
        elif name == "Rectangle":
            figures.append(Rectangle(*nums))
        elif name == "Circle":
            figures.append(Circle(*nums))
        elif name ==  "Parallelogram":
            figures.append(Parallelogram(*nums))
        elif name == "Trapeze":
            figures.append(Trapeze(*nums))

max_area_fig = figures[0]
for fig in figures:
    try:
        if fig.area() > max_area_fig.area():
            max_area_fig = fig
    except:
        pass

max_perimeter_fig = figures[0]
for fig in figures:
    if fig.perimeter() > max_perimeter_fig.perimeter():
        max_perimeter_fig

print("Фігура з найбільшою площею:")
print(type(max_area_fig).__name__, max_area_fig.area())

print ()

print("Фігура з найбільшим периметром:")
print(type(max_perimeter_fig).__name__, max_perimeter_fig.perimeter())
