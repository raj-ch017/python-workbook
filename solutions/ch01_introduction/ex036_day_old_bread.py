"""

Exercise 36: Day Old Bread

A bakery charges $3.49 for a loaf of bread and takes 60% off loaves that are a day old.
Read how many day-old loaves someone is buying, and print the regular price, the discount, and the total to pay. Put each amount on its own line with a label. Show two decimal
places and commas in large values, and line up the decimal points.

"""

PRICE = 3.49
DISCOUNT = 0.60

loaves = int(input("Enter the number of loaves of bread: "))

regular = loaves * PRICE
discount = regular * DISCOUNT
total = regular - discount

print(f"Regular price: ${regular:>10,.2f}")
print(f"Discount:      ${discount:>10,.2f}")
print(f"Total:         ${total:>10,.2f}")
