"""

Exercise 18: Area and Volume

Read a radius r. Print the area of a circle with that radius and the volume of a sphere
with that radius, taking the value of pi from the math module.

    area = pi * r ** 2
    volume = (4 / 3) * pi * r ** 3

"""

import math

radius = float(input("Enter the radius of the circle: "))

pi_value = math.pi

area = round(pi_value * (radius ** 2), 1)
print("The area of the circle with radius {} unit is {} square unit.".format(radius, area))

volume = round((4/3) * pi_value * (radius ** 3), 1)
print("The volume of a sphere with radius {} unit is {} cube unit.".format(radius, volume))
