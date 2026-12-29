"""

Exercise 65: What Day of the Week is January 1?

This formula gives the day of the week for 1 January of any year:

    day = (year + floor((year - 1) / 4) - floor((year - 1) / 100)
           + floor((year - 1) / 400)) % 7

The answer is a number from 0 to 6, where 0 is Sunday, 1 is Monday and so on up to 6 for
Saturday. Read a year, and print the name of the day that it starts on. For example, 1
January 2027 is a Friday.

"""

import math 

user_year = int(input("Enter year: "))

day_num = (user_year + math.floor((user_year - 1) / 4) - math.floor((user_year - 1) / 100) + math.floor((user_year - 1) / 400)) % 7

if day_num == 0:
    day = "Sunday"

elif day_num == 1:
    day = "Monday"

elif day_num == 2:
    day = "Tuesday"

elif day_num == 3:
    day = "Wednesday"

elif day_num == 4:
    day = "Thursday"

elif day_num == 5:
    day = "Friday"

elif day_num == 6:
    day = "Saturday"

else:
    print("Calculation yielded invalid number.")

print(f"1 January {user_year} is a {day}")
