"""

Exercise 3: Area of a Room

Read the length and the width of a room as decimal numbers, then calculate and print
its area. Choose either feet or metres, and show the unit both when asking for the
values and when printing the result.

"""

length_m = float(input("Please enter the length of the room (in m): "))
width_m = float(input("Please enter the width of the room (in m): "))

area = round(length_m * width_m, 3)
print("The area of the room is {} square meter.".format(area))

