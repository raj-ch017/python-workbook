"""

Exercise 34: Sum the Digits

Read a four-digit integer and add up its digits. Print the whole sum, not just the
answer. For example, 2718 should give:

    2 + 7 + 1 + 8 = 18

"""

number = int(input("Please enter a four-digit integer: "))

thousands = number // 1000
hundreds = number // 100 % 10
tens = number // 10 % 10
ones = number % 10

total = thousands + hundreds + tens + ones

print(f"{thousands} + {hundreds} + {tens} + {ones} = {total}")
