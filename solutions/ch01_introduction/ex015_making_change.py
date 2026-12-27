"""

Exercise 15: Making Change

A self-checkout machine has to give change using as few coins as possible. Read an amount
in cents as an integer, and print how many of each coin the customer should get. The
machine holds these Canadian coins:

    toonie      $2.00
    loonie      $1.00
    quarter     $0.25
    dime        $0.10
    nickel      $0.05
    penny       $0.01

For example, 387 cents is 1 toonie, 1 loonie, 3 quarters, 1 dime and 2 pennies.

"""

cents = int(input("Enter the change amount in cents: "))

toonies = cents // 200
cents = cents % 200

loonies = cents // 100
cents = cents % 100

quarters = cents // 25
cents = cents % 25

dimes = cents // 10
cents = cents % 10

nickels = cents // 5
pennies = cents % 5

print(f"Toonies:  {toonies}")
print(f"Loonies:  {loonies}")
print(f"Quarters: {quarters}")
print(f"Dimes:    {dimes}")
print(f"Nickels:  {nickels}")
print(f"Pennies:  {pennies}")
