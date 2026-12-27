"""

Exercise 4: Area of a Field

A farmer measures a field in feet. Read its length and width, and print its area in
acres. One acre is 43,560 square feet.

"""

length_ft = float(input("Enter the length of the field (in ft): "))
width_ft = float(input("Enter the width of the field (in ft): "))

area_ft = length_ft * width_ft # calculated in feet

# 1 acre = 43560 square feet

area_acre = round(area_ft / 43560, 3)

print("Area of the field is {} acres.".format(area_acre))



