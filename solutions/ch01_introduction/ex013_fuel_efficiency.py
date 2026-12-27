"""

Exercise 13: Fuel Efficiency

Americans usually give a car's fuel efficiency in miles per gallon (MPG), while Canadians use litres per 100 kilometres (L/100 km). Look up how the two are related, then write a program that reads a value in MPG and prints the same efficiency in L/100 km.

"""

unit_american = float(input("Enter the fuel efficiency in miles-per-gallon: "))

units_canadian = 235.215 / unit_american

print("The fuel efficiency in Canadian Units is {} litres/100 km.".format(round(units_canadian,3)))