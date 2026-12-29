"""

Exercise 44: Classifying Triangles

Triangles can be sorted into three types by the lengths of their sides:

- equilateral: all three sides are equal
- isosceles: exactly two sides are equal
- scalene: all three sides are different

Read the lengths of the three sides, and print the type of the triangle.

"""

sideA = float(input("Enter the side length 1 of triangle: "))
sideB = float(input("Enter the side length 2 of triangle: "))
sideC = float(input("Enter the side length 3 of triangle: "))

if sideA == sideB == sideC:
    print("The triangle is: Equilateral")
elif sideA == sideB or sideA == sideC or sideB == sideC:
    print("The triangle is: Isosceles")
else:
    print("The triangle is: Scalene")
