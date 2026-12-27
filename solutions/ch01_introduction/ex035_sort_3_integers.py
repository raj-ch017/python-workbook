"""

Exercise 35: Sort 3 Integers

Read three integers and print them from smallest to largest. Find the smallest with min
and the largest with max. The middle one is what remains when you subtract both of those
from the sum of all three.

"""

first_int = int(input("Please enter an integer of your choice: "))
second_int = int(input("Please enter the second integer of your choice: "))
third_int = int(input("Please enter the third integer of your choice: "))

max_val = max(first_int,second_int,third_int)
min_val = min(first_int,second_int,third_int)

s = first_int + second_int + third_int
mid_val = s - (max_val + min_val)

print("\nHere are the integers you entered: {}, {} and {}".format(first_int,second_int,third_int))
print("Here are the integers in ascending order: {}, {}, {}".format(min_val,mid_val,max_val))
