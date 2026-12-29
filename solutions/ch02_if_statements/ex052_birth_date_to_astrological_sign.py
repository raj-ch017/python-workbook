"""

Exercise 52: Birth Date to Astrological Sign

Horoscopes are based on the position of the sun on the day a person was born. The year is
divided into twelve signs:

    Sign          From           To
    -----------   ------------   ------------
    Capricorn     December 22    January 19
    Aquarius      January 20     February 18
    Pisces        February 19    March 20
    Aries         March 21       April 19
    Taurus        April 20       May 20
    Gemini        May 21         June 20
    Cancer        June 21        July 22
    Leo           July 23        August 22
    Virgo         August 23      September 22
    Libra         September 23   October 22
    Scorpio       October 23     November 21
    Sagittarius   November 22    December 21

Read the month and the day of the user's birth, and print a message with their sign.

"""

user_month = input("Enter the month of birthday: ").title()
user_day = int(input("Enter the day of birthday: "))

out_str = user_month + " " + str(user_day)
zodiac = ""

if user_month == "January":

    if user_day <= 19:
        zodiac = "Capricorn"
    else:
        zodiac = "Aquarius"

elif user_month == "February":

    if user_day <= 18:
        zodiac = "Aquarius"
    else:
        zodiac = "Pisces"

elif user_month == "March":

    if user_day <= 20:
        zodiac = "Pisces"
    else:
        zodiac = "Aries"

elif user_month == "April":

    if user_day <= 19:
        zodiac = "Aries"
    else:
        zodiac = "Taurus"

elif user_month == "May":

    if user_day <= 20:
        zodiac = "Taurus"
    else:
        zodiac = "Gemini"

elif user_month == "June":

    if user_day <= 20:
        zodiac = "Gemini"
    else:
        zodiac = "Cancer"

elif user_month == "July":

    if user_day <= 22:
        zodiac = "Cancer"
    else:
        zodiac = "Leo"

elif user_month == "August":

    if user_day <= 22:
        zodiac = "Leo"
    else:
        zodiac = "Virgo"

elif user_month == "September":

    if user_day <= 22:
        zodiac = "Virgo"
    else:
        zodiac = "Libra"

elif user_month == "October":

    if user_day <= 22:
        zodiac = "Libra"
    else:
        zodiac = "Scorpio"

elif user_month == "November":

    if user_day <= 21:
        zodiac = "Scorpio"
    else:
        zodiac = "Sagittarius"

elif user_month == "December":

    if user_day <= 21:
        zodiac = "Sagittarius"
    else:
        zodiac = "Capricorn"

else:
    print("Invalid date entered!")

if zodiac != "":
    print(f"The date {out_str} has {zodiac} as its zodiac sign!")
