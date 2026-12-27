"""

Exercise 11: Arithmetic

Read two integers, a and b, then calculate and print:

- a plus b
- a minus b
- a times b
- the quotient of a divided by b
- the remainder of a divided by b
- the base-10 logarithm of a
- a to the power of b

The math module has a function for the logarithm.

"""

import math

int1 = int(input("Please enter an integer: "))
int2 = int(input("Please enter another integer: "))

# operation 1 - sum
the_sum = int1 + int2
print("\nThe sum of {} and {} is {}".format(int1, int2, the_sum))

# operation 2 - difference (a-b)
the_diff = int1 - int2
print("The difference when {} is subtracted from {} is {}".format(int2, int1, the_diff))

# operation 3 - product
the_product = int1 * int2
print("The product of {} times {} is {}".format(int1, int2, the_product))

# operation 4 - quotient of a divided by b
the_quotient = int1 / int2
print("The quotient of dividing {} by {} is {}".format(int1, int2, the_quotient))

# operation 5 - remainder of a divided by b
remind = int1 % int2
print("The remainder of dividing {} by {} is {}".format(int1, int2, remind))

# operation 6 - log base 10 of (a)
the_log = math.log10(int1)
print("The result of log base 10 of {} is {}".format(int1, the_log))

# operation 7 - a raised to power (b)
the_exp = int1 ** int2
print("Raising {} to the power {} is {}".format(int1, int2, the_exp))
