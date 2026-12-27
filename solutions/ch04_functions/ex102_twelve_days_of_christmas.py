# author: @raj-ch017

"""
Exercise 102: The Twelve Days of Christmas

The Twelve Days of Christmas is a repetitive song that describes an increasingly long list 
of gifts sent to one's true love on each of 12 days. A single gift is sent on the first day.
A new gift is added to the collection on each additional day, and then the complete collection
is sent. The first three verses of the song are shown below:

    On the first day of Christmas:
    my true love sent to me:
    A partridge on a tree

    On the second day of Christmas:
    my true love sent to me:
    Two turtle doves,
    And a patridge on a tree

    On the third day of Christmas:
    my true love sent to me:
    Three French hens,
    Two turtle doves,
    And a partridge on a tree

Your task is to write a program that displays the complete complete lyrics for Twelve Days of 
Christmas. Write a function that takes the verse number as it's only parameter and displays
the specified verse of the song. Then call that function 12 times with integers increasing
from 1 to 12.

Each item that is sent to the recipient in the song should only appear once in your program,
with the possible expection of partridge. It may appear twice if that helps you handle 
the difference between "A partridge in a pear tree" in the first verse and "And a partridge
in a pear tree" in the subsequent verses. Import your solution to Exercise 101 to help you
complete this exercise.

"""

#user_in = int(input("Enter the verse number: "))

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

def displayVerse(user_1):

    print("On the {} day of Christmas,".format(ordinal(user_1)))
    print("my true love send me:")

    if user_1 >= 12:
        print("Twelve drummers drumming")
    if user_1 >= 11:
        print("Eleven pipers piping")
    if user_1 >= 10:
        print("Ten lords a-leaping")
    if user_1 >= 9:
        print("Nine ladies dancing")
    if user_1 >= 8:
        print("Eight maids a-milking")
    if user_1 >= 7:
        print("Seven swarns a-swimming")
    if user_1 >= 6:
        print("Six geese a-laying")
    if user_1 >= 5:
        print("Five gold rings")
    if user_1 >= 4:
        print("Four calling birds")
    if user_1 >= 3:
        print("Three French Hens")
    if user_1 >= 2:
        print("Two turtledoves")
    if user_1 >= 1:
        if user_1 == 1:
            print("A ",end ="")
        elif user_1 > 1:
            print("And a ",end = "")
        print("partridge in a pear tree")


def checker():
    for i in range(1,13):
        displayVerse(i)

#checker()

displayVerse(3)






