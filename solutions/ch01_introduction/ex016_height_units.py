"""

Exercise 16: Height Units

Even in countries that use the metric system, many people know their height in feet and
inches. Read a height as a number of feet followed by a number of inches, and print it in
centimeters. One foot is 12 inches, and one inch is 2.54 cm.

"""

num_foot = int(input("Enter the units of feet for your height: "))
num_inches = float(input("Enter the units of inches for your height: "))

num_foot2cm = num_foot * 12 * 2.54
num_cm = num_inches * 2.54

total_cm = round(num_foot2cm + num_cm, 1)

print("Your height {} feet {} inches is equivalent to {} cm.".format(num_foot,num_inches,total_cm))
