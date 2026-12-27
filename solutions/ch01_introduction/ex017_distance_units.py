"""

Exercise 17: Distance Units

Read a distance in feet and print the same distance in inches, yards, and miles.
Look up any conversion factors you don't know.

"""

num_feet = float(input("Enter a distance in feet: "))

num_inches = num_feet * 12
print("{} feet = {} inches".format(num_feet,num_inches))

num_yard = num_feet / 3
print("{} feet = {} yards".format(num_feet,num_yard))

num_mile = num_feet / 5280
print("{} feet = {} miles".format(num_feet,num_mile))
