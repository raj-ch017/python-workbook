"""

Exercise 9: Compound Interest

A savings account pays 4% interest a year. The interest is added to the balance at the
end of each year, so it earns interest too from then on. Read the amount first deposited,
and print the balance after one, two, and three years, each formatted as money.

"""

rate = 0.04

balance = float(input("Enter the amount deposited: "))

balance_1 = round(balance + (rate * balance), 2)
print(f"Balance at the end of year one: ${balance_1:,.2f}")

balance_2 = round(balance_1 + (rate * balance_1), 2)
print(f"Balance at the end of year two: ${balance_2:,.2f}")

balance_3 = round(balance_2 + (rate * balance_2), 2)
print(f"Balance at the end of year three: ${balance_3:,.2f}")
