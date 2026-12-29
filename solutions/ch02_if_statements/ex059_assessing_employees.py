"""

Exercise 59: Assessing Employees

A company rates its employees once a year. The only ratings it uses are 0.0, 0.4, and
anything from 0.6 upwards:

    Rating        Performance
    -----------   ------------
    0.0           Unacceptable
    0.4           Acceptable
    0.6 or more   Meritorious

An employee's raise is their rating multiplied by $2,400.00. Read a rating, and print the
level of performance and the amount of the raise. If the rating isn't one that the company
uses, print an error message.

"""

user_in = float(input("Enter the rating: "))

if user_in == 0.0:
    print("Performance rating: Unacceptable performance")
    print("Raise amount: $0.0")

elif user_in == 0.4:
    print("Performance rating: Acceptable performance")
    print(f"Raise amount: ${user_in * 2400:.2f}")

elif user_in >= 0.6:
    print("Performance rating: Meritorious performance")
    print(f"Raise amount: ${user_in * 2400:.2f}")

else:
    print("Invalid rating entered!")
