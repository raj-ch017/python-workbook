"""

Exercise 41: Name that Shape

Read a number of sides, and print a message with the name of the shape that has that many.
Cover every shape from 3 to 10 sides, and print an error message for any other number.

"""

side = int(input("Enter the number of sides: "))

if side < 3:
    print("Error! Invalid input!")

elif side == 3:
    print("{}-sided shape: Triangle".format(side))

elif side == 4:
    print("{}-sided shape: Quadrilateral".format(side))

elif side == 5:
    print("{}-sided shape: Pentagon".format(side))

elif side == 6:
    print("{}-sided shape: Hexagon".format(side))

elif side == 7:
    print("{}-sided shape: Heptagon".format(side))

elif side == 8:
    print("{}-sided shape: Octagon".format(side))

elif side == 9:
    print("{}-sided shape: Nonagon".format(side))

elif side == 10:
    print("{}-sided shape: Decagon".format(side))

else:
    print("Error! Input value exceeded domain.")
