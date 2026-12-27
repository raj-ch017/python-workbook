"""

Exercise 7: Sum of the First n Positive Integers

Read a positive integer n and print the sum of all the integers from 1 up to n. There is
a formula for this, so no loop is needed:

    sum = n * (n + 1) / 2

For example, n = 10 gives 55.

"""

num = int(input("Enter a positive integer: "))

num_sum = (num * (num + 1)) / 2

print("The sum of integers from 1 to {} is {}".format(num, int(num_sum)))
