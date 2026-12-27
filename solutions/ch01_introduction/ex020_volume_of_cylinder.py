"""

Exercise 20: Volume of a Cylinder

The volume of a cylinder is the area of its circular base times its height. Read the
radius and the height, and print the volume rounded to one decimal place.

"""

import math

pi_val = math.pi 

radius = float(input("Enter the radius of the cylinder: "))
area = pi_val * (radius ** 2)

height = float(input("Enter the height of the cylinder: "))

volume = height * area

print(f"The volume of a cylinder with radius {radius} unit and height {height} unit is {volume:.1f} cube unit.")
