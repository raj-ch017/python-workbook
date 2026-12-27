"""

Exercise 27: Units of Time (Again)

Now do Exercise 26 in reverse. Read a number of seconds and print the same length of time
in the form D:HH:MM:SS (days, hours, minutes, seconds). Hours, minutes and seconds always
take exactly two digits, with a leading zero if needed. Look up how to ask for leading
zeros in a format specifier.

For example, 93784 seconds is 1:02:03:04.

"""

total = int(input("Enter the number of seconds: "))

days = total // 86400
hours = total % 86400 // 3600
minutes = total % 3600 // 60
seconds = total % 60

print(f"{total} seconds is {days}:{hours:02d}:{minutes:02d}:{seconds:02d}")
