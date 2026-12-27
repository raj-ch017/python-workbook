"""

Exercise 25: Area of a Regular Polygon

In a regular polygon, all sides have the same length and all angles are equal. For n
sides of length s:

    area = (n * s ** 2) / (4 * tan(pi / n))

Read s and n, and print the area of the polygon.

"""

import math

pi = math.pi

length = float(input("Enter the length of the polygon: "))

num = int(input("Enter the number of sides: "))

numerator = (num) * ((length) ** 2)
denominator = 4 * math.tan(pi/num)

area = numerator / denominator

print(f"The area of regular polygon with {num} sides and length {length:.2f} unit is {area:.2f} square unit")