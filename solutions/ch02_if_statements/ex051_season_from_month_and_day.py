"""

Exercise 51: Season from Month and Day

The first day of each season changes slightly from year to year. For this exercise, use these
dates:

    Season   First day
    ------   ------------
    Spring   March 20
    Summer   June 21
    Fall     September 22
    Winter   December 21

Read the name of a month and then a day as an integer. Print the season for that date.

"""

user_month = input("Enter a month: ").title()
user_day = int(input("Enter a day: "))

season = ""

if user_day < 1 or user_day > 31:
    print("Invalid day entered.")

elif user_month == "January" or user_month == "February" or (user_month == "March" and user_day < 20) or (user_month == "December" and user_day >= 21):
    season = "winter"

elif user_month == "March" or user_month == "April" or user_month == "May" or (user_month == "June" and user_day < 21):
    season = "spring"

elif user_month == "June" or user_month == "July" or user_month == "August" or (user_month == "September" and user_day < 22):
    season = "summer"

elif user_month == "September" or user_month == "October" or user_month == "November" or user_month == "December":
    season = "fall"

else:
    print("Enter a valid month!")

if season != "":
    print(f"{user_month} {user_day} is in {season}.")
