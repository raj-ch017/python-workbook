"""

Exercise 48: Date to Holiday Name

Three of Canada's national holidays are on the same date every year:

    Date          Holiday
    -----------   --------------
    January 1     New Year's Day
    July 1        Canada Day
    December 25   Christmas Day

Read a month and a day. If they match one of these holidays, print its name. Otherwise, say
that the date is not a fixed-date holiday.

"""

holiday1 = "January 1"
holiday2 = "July 1"
holiday3 = "December 25"

user_month = input("Enter a month: ")
user_date = input("Enter a date: ")

user_in = user_month + " " + user_date

if user_in == holiday1:
    print("The day is a holiday!")
    print("It's New Year's Day on {}".format(user_in))
elif user_in == holiday2:
    print("The day is a holiday!")
    print("It's Canada Day on {}".format(user_in))
elif user_in == holiday3:
    print("The day is a holiday!")
    print("It's Christmas Day on {}".format(user_in))
else:
    print("{} does not correspond with a holiday.".format(user_in))
