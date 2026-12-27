"""

Exercise 37: Length of a Spiral

Picture a spiral as a set of connected rings, all the same distance apart. Its length can
be found from the number of rings and the average diameters of the first (smallest) and
last (largest) ring:

    length = pi * rings * (first + last) / 2

Read those three values and print the length rounded to one decimal place. For example,
10 rings growing from a diameter of 2 to a diameter of 6 give a length of 125.7.

"""

import math

ring_num = int(input("Enter the number of rings in spiral: "))

small_diameter = float(input("Enter the diameter of smallest ring: "))
large_diameter = float(input("Enter the diameter of largest ring: "))

length = math.pi * ring_num * (small_diameter + large_diameter) / 2

print(f"\nFor {ring_num} rings growing from {small_diameter} to {large_diameter}, the length is {length:.1f}")
