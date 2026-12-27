# author: @raj-ch017

"""
Exercise 101: Convert an Integer to it's Ordinal Number

Words like first, second and third are referred to as ordinal numbers. In this exercise, 
you will write a function that takes an integer as it's only parameter and returns a string
containing the appropriate English ordinal number as its only result. Your function must handle
the integers between 1 and 12 (inclusive). It should return an empty string if a value outside
this range is provided as a parameter. Include a main program that demonstrates your function 
by displaying each integer from 1 to 12 and it's ordinal number. Your main program should only
run when your file has not been imported into another program.

"""

user_in = int(input("Enter an integer between 1 and 12: "))

def ordinal(user_1):
    if user_1 == 1:
        return "First"
    elif user_1 == 2:
        return "Second"
    elif user_1 == 3:
        return "Third"
    elif user_1 == 4:
        return "Fourth"
    elif user_1 == 5:
        return "Fifth"
    elif user_1 == 6:
        return "Sixth"
    elif user_1 == 7:
        return "Seventh"
    elif user_1 == 8:
        return "Eighth"
    elif user_1 == 9:
        return "Ninth"
    elif user_1 == 10:
        return "Tenth"
    elif user_1 == 11:
        return "Eleventh"
    elif user_1 == 12:
        return "Twelfth"
    else:
        return " "

out_str = ordinal(user_in)
print("Input number {} has ordinal number {}".format(user_in,out_str))



