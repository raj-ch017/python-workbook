"""

Exercise 33: Units of Pressure

Read a pressure in kilopascals and print it in pounds per square inch, in millimeters of
mercury, and in atmospheres. Look up the conversion factors.

"""

in_press = float(input("Please enter the pressure in kilo-pascals: "))

#converting kilo-pascal to pounds per square inch
press_1 = in_press * 0.145038
print("{} kilopascals = {} pounds/sq in".format(in_press,press_1))

#converting kilo-pascal to millimeter of Mercury
press_2 = in_press * 7.50062
print("{} kilopascals = {} mm Hg".format(in_press,press_2))

#converting kilo-pascal to atmospheres
press_3 = in_press * 0.00986923
print("{} kilopascals = {} atmospheres".format(in_press,press_3))
