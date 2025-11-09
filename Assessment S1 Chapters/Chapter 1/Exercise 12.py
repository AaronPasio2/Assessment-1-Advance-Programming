import math

def square_area(side):
 return side * side

def circle_area(radius):
 return math.pi * radius ** 2

def triangle_area(base, height):
 return 0.5 * base * height

print("Choose an option:")
print("1 - Square\n2 - Circle\n3 - Triangle")

opt = input("Enter your choice: ")

if opt == "1":
 s = float(input("Enter side: "))
 print("Square area =", square_area(s))
elif opt == "2":
 r = float(input("Enter radius: "))
 print("Circle area =", round(circle_area(r), 2))
elif opt == "3":
 b = float(input("Enter base: "))
 h = float(input("Enter height: "))
 print("Triangle area =", triangle_area(b, h))
else:
 print("Invalid option.")
