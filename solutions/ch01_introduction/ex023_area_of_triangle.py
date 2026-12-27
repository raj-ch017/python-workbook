"""

Exercise 23: Area of a Triangle

Read the base b and the height h of a triangle, and print its area.

    area = b * h / 2
    
"""

base = float(input("Enter the base of the triangle: "))

height = float(input("Enter the height of the triangle: "))

area = (base * height) / 2

print("The area of a triangle with height {} unit and base {} unit is {} square unit.".format(height,base,area))