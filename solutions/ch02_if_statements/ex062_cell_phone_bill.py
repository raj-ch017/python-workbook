"""

Exercise 62: Cell Phone Bill

A phone plan costs $15.00 a month, with 50 minutes and 50 text messages included. Each extra
minute costs $0.25 and each extra message costs $0.15. Every bill also has a $0.44 fee that
supports 911 call centers. A 5% sales tax is added to the entire bill, including that fee.

Read the number of minutes and messages used in a month. Print the base charge, the charge
for extra minutes, the charge for extra messages, the 911 fee, the tax, and the total. Leave
out the two lines for extras when there are none. Show every amount with two decimal places.

"""

minutes = int(input("Enter the number of minutes used: "))
texts = int(input("Enter the number of text messages used: "))

base = 15.00
fee_911 = 0.44
extra_minutes = 0
extra_texts = 0

if minutes > 50:
    extra_minutes = (minutes - 50) * 0.25
if texts > 50:
    extra_texts = (texts - 50) * 0.15

subtotal = base + extra_minutes + extra_texts + fee_911
tax = subtotal * 0.05

print(f"Base charge:    ${base:.2f}")

if extra_minutes > 0:
    print(f"Extra minutes:  ${extra_minutes:.2f}")
if extra_texts > 0:
    print(f"Extra messages: ${extra_texts:.2f}")

print(f"911 fee:        ${fee_911:.2f}")
print(f"Tax:            ${tax:.2f}")
print(f"Total:          ${subtotal + tax:.2f}")
