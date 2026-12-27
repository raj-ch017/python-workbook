"""

Exercise 12: Pizza Planning

You are ordering pizza for some friends. A pizza is cut into eight slices, and everybody
eats the same number of them. Read the number of people and the number of slices each one
will eat. Print how many pizzas to order, remembering that you can only buy whole ones,
and how many slices will be left over. The ceil function in the math module rounds a
number up. For example, 7 people, each eating 3 slices, need 3 pizzas, with 3 slices left.

"""

import math

num_people = int(input("Enter the number of people: "))
num_slices = int(input("Enter the number of slices per person: "))

total_slices = num_people * num_slices

num_pizza = math.ceil(total_slices / 8)

slices_left = (num_pizza * 8) - total_slices

print("For {} people each eating {} slices, we need to order {} pizzas. {} slices will be left.".format(num_people, num_slices, num_pizza, slices_left))
