""" 

Exercise 29: When is Easter?

Easter falls on the first Sunday after the first full moon of spring, so its date changes
from year to year, between 22 March and 25 April. The Anonymous Gregorian algorithm
finds it using only whole-number division and remainders:

    a = year % 19
    b = year // 100
    c = year % 100
    d = b // 4
    e = b % 4
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i = c // 4
    k = c % 4
    l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451
    month = (h + l - 7 * m + 114) // 31
    day = (h + l - 7 * m + 114) % 31 + 1

Read a year and print a message giving the date of Easter that year. For example, Easter
2026 is on 5 April.

"""

user_year = int(input("Enter the year for Easter: "))

val1 = user_year % 19 #a
val2 = user_year // 100 #b
val3 = user_year % 100 #c

val4 = val2 // 4 #d
val5 = val2 % 4 #e

val6 = (val2 + 8) // 25 #f
val7 = (val2 - val6 + 1) // 3 #g

val8 = (19 * val1 + val2 - val4 - val7 + 15) % 30 #h

val9 = val3 // 4 #i
val10 = val3 % 4 #k

val11 = (32 + 2 * val5 + 2 * val9 - val8 - val10) % 7 #l

val12 = (val1 + 11 * val8 + 22 * val11) // 451 #m

month = (val8 + val11 - 7 * val12 + 114) // 31
day = (val8 + val11 - 7 * val12 + 114) % 31 + 1

print(f"For year {user_year}, Easter is on day {day} of month {month}.")