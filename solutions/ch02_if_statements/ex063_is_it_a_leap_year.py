"""

Exercise 63: Is it a Leap Year?

The Earth takes slightly more than 365 days to go around the Sun. To make up for this, some
years have an extra day, 29 February. To check a year, go through these rules in order and
stop at the first one that fits:

- it divides by 400: leap year
- it divides by 100: not a leap year
- it divides by 4: leap year
- anything else: not a leap year

Read a year, and print whether it is a leap year.

"""

user_in = int(input("Enter a year: "))

if user_in % 400 == 0:
    print("{} is a leap year.".format(user_in))

elif user_in % 100 == 0:
    print("{} is not a leap year".format(user_in))
else:
    if user_in % 4 == 0:
        print("{} is a leap year".format(user_in))
    else:
        print("{} is not a leap year.".format(user_in))
