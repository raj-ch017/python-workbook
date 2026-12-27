"""

Exercise 28: Current Time

Python's time module has a function called asctime that reads the computer's clock and
returns the date and time as readable text. Use it to print the current date and time.
Nothing is read from the user.

"""

import time

the_time = time.asctime()
the_date = the_time[:10]
act_time = the_time[11:-5]
year = the_time[-4:]

print("Today's date is {} {}.".format(the_date, year))
print("The time is: {}".format(act_time))
