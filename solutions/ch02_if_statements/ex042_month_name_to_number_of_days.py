"""

Exercise 42: Month Name to Number of Days

Read the name of a month and print how many days it has. For February, print "28 or 29 days"
to allow for leap years.

"""

month = input("Enter the name of a month: ").lower()

if month == "january" or month == "march" or month == "may" or month == "july" or month == "august" or month == "october" or month == "december":
    print("{} has 31 days.".format(month.title()))

elif month == "february":
    print("{} has 28 or 29 days".format(month.title()))

elif month == "april" or month == "june" or month == "september" or month == "november":
    print("{} has 30 days".format(month.title()))

else:
    print("Invalid month entered")
