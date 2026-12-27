"""

Exercise 26: Units of Time

Read a length of time as four numbers: days, hours, minutes, and seconds. Print how many
seconds that is in total. For example, 1 day, 2 hours, 3 minutes, and 4 seconds is 93,784
seconds.

"""

days = int(input("Enter the number of days: "))
hours = int(input("Enter the number of hours: "))
minutes = int(input("Enter the number of minutes: "))
seconds = int(input("Enter the number of seconds: "))

the_sec = (days * 24 * 3600) + (hours * 3600) + (minutes * 60) + seconds

print("{} days : {} hours : {} minutes : {} seconds = {} seconds".format(days,hours,minutes,seconds,the_sec))
