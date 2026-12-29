"""

Exercise 38: Even or Odd?

Read an integer, and print a message saying whether it is even or odd.

"""

num = int(input("Enter an integer: "))

if num % 2 == 0:
    print("{} is even.".format(num))
else:
    print("{} is odd.".format(num))
