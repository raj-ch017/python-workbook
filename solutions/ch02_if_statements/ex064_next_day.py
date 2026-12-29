"""

Exercise 64: Next Day

Read a date as three separate numbers (year, month, day) and print the date of the following
day. For example, 30 April 2023 is followed by 1 May 2023. The program has to handle the end
of a month, the end of a year, and leap years.

"""

year = int(input("Enter year: "))
month = int(input("Enter month (in numeric form): "))
day = int(input("Enter day: "))

# Is it a leap year? (Exercise 63)
if year % 400 == 0:
    is_leap = True
elif year % 100 == 0:
    is_leap = False
elif year % 4 == 0:
    is_leap = True
else:
    is_leap = False

# What is the last day of this month?
if month == 2 and is_leap:
    last_day = 29
elif month == 2:
    last_day = 28
elif month == 4 or month == 6 or month == 9 or month == 11:
    last_day = 30
else:
    last_day = 31

# Move forward one day
if day < last_day:
    day = day + 1
elif month < 12:
    month = month + 1
    day = 1
else:
    year = year + 1
    month = 1
    day = 1

print(f"The next date: {year}-{month:02d}-{day:02d}")
