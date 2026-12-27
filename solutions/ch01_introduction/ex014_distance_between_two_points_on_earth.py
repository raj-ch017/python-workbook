"""

Exercise 14: Distance Between Two Points on Earth

Because the Earth is round, the distance between two places can't be found with the
Pythagorean theorem. If the places have latitude and longitude (t1, g1) and (t2, g2), the
distance along the surface in kilometres is:

    distance = 6371.01 * arccos(sin(t1) * sin(t2) + cos(t1) * cos(t2) * cos(g1 - g2))

Read the latitude and longitude of two places in degrees, and print the distance between
them in kilometres. Python's trigonometric functions work in radians, so convert the
angles first.

"""

import math

lat_A = float(input("Enter the latitude of point A (in degrees): "))
long_A = float(input("Enter the longitude of point A (in degrees): "))

lat_B = float(input("Enter the latitude of point B (in degrees): "))
long_B = float(input("Enter the longitude of point B (in degrees): "))

# (lat_A,long_A) and (lat_B,long_B) are the two points

lat_radA = math.radians(lat_A)
long_radA = math.radians(long_A)

lat_radB = math.radians(lat_B)
long_radB = math.radians(long_B)

term1 = math.sin(lat_radA) * math.sin(lat_radB)
term2 = math.cos(lat_radA) * math.cos(lat_radB) * math.cos(long_radA - long_radB)

distance = 6371.01 * math.acos(term1 + term2)

print(f"The distance between ({lat_A},{long_A}) deg and ({lat_B},{long_B}) deg is {distance:.2f} km.")

# Coordinates of London: (51,0.12)
# Coordinates of New York: (40,74)
# Distance: 5637.51 km
