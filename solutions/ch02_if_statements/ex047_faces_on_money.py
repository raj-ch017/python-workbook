"""

Exercise 47: Faces on Money

Many countries put portraits of important people on their money. These are the people on
banknotes in the United States:

    Banknote   Person
    --------   ------------------
    $1         George Washington
    $2         Thomas Jefferson
    $5         Abraham Lincoln
    $10        Alexander Hamilton
    $20        Andrew Jackson
    $50        Ulysses S. Grant
    $100       Benjamin Franklin

Read the value of a banknote and print the name of the person on it. If there is no such
banknote, print an error message.

"""

user_in = int(input("Enter the amount (in $): "))

if user_in == 1:
    print("${} has George Washington.".format(user_in))

elif user_in == 2:
    print("${} has Thomas Jefferson.".format(user_in))

elif user_in == 5:
    print("${} has Abraham Lincoln.".format(user_in))

elif user_in == 10:
    print("${} has Alexander Hamilton.".format(user_in))

elif user_in == 20:
    print("${} has Andrew Jackson.".format(user_in))

elif user_in == 50:
    print("${} has Ulysses S. Grant.".format(user_in))

elif user_in == 100:
    print("${} has Benjamin Franklin.".format(user_in))

else:
    print("No such denomination exists!")
