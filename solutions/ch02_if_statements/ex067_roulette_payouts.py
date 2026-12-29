"""

Exercise 67: Roulette Payouts

A roulette wheel has 38 spaces. 0 and 00 are green. These 18 numbers are red, and the other 18
numbers from 1 to 36 are black:

    1, 3, 5, 7, 9, 12, 14, 16, 18, 19, 21, 23, 25, 27, 30, 32, 34, 36

This exercise looks at only four kinds of bet:

- a single number (1 to 36, 0 or 00)
- red or black
- odd or even (0 and 00 don't count as even)
- 1 to 18 or 19 to 36

Use Python's random number generator to spin the wheel. Print the result, followed by every
bet that wins. For example, for 13:

    The spin resulted in 13...
    Pay 13
    Pay Black
    Pay Odd
    Pay 1 to 18

For 0 or 00, only the single number wins, so print just "Pay 0" or "Pay 00".

"""

import random

num = random.randint(0, 37)

if num == 37:
    print("The spin resulted in 00...")
    print("Pay 00")

elif num == 0:
    print("The spin resulted in 0...")
    print("Pay 0")

else:
    print(f"The spin resulted in {num}...")
    print(f"Pay {num}")

    if (num <= 10 or (num >= 19 and num <= 28)) and num % 2 == 1:
        print("Pay Red")

    elif ((num >= 11 and num <= 18) or num >= 29) and num % 2 == 0:
        print("Pay Red")

    else:
        print("Pay Black")

    if num % 2 == 0:
        print("Pay Even")
    else:
        print("Pay Odd")

    if num <= 18:
        print("Pay 1 to 18")
    else:
        print("Pay 19 to 36")
