"""

Exercise 39: Dog Years

People often say that one human year equals seven dog years, but dogs grow up much faster
than that at first. A better estimate counts 10.5 dog years for each of the first two human
years, and 4 dog years for every human year after that.

Read a number of human years and print it in dog years using the better estimate. Make sure
it works both below and above two years, and print an error message for a negative number.

"""

years = float(input("Enter human years: "))

if years < 0:
    print("The number of years can't be negative.")

elif years <= 2:
    print(f"Equivalent dog years: {years * 10.5}")

else:
    print(f"Equivalent dog years: {21 + (years - 2) * 4}")
