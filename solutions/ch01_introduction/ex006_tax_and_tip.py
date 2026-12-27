"""

Exercise 6: Tax and Tip

Read the price of a restaurant meal and calculate the tax and tip. Use the tax rate
where you live. The tip is 18% of the meal price, not counting the tax. Print the tax,
the tip, and the grand total (meal, tax, and tip together). Write each one as an amount of
money: a dollar sign, two decimal places, and commas in large values.

"""

cost_meal = float(input("Enter the cost of your meal: "))
cost_tip = round((18 * cost_meal) / 100, 2)
print(f"The tip amount is ${cost_tip:,.2f}")

tax_charge = round((9 * cost_meal) / 100, 2)
print(f"The tax amount is ${tax_charge:,.2f}")

total_cost = cost_meal + cost_tip + tax_charge
print(f"Grand Total is ${total_cost:,.2f}")

