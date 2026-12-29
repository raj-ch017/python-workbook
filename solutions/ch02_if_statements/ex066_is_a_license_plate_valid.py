"""

Exercise 66: Is a License Plate Valid?

In one region, older license plates have three capital letters followed by three digits,
such as ABC123. When those ran out, newer plates switched to four digits followed by three
capital letters, such as 1234ABC.

Read a string, and say whether it is a valid older plate, a valid newer plate, or neither.

"""

plate = input("Enter a license plate: ")

if len(plate) == 6 and plate[:3].isalpha() and plate[:3].isupper() and plate[3:].isdigit():
    print(f"{plate} is a valid older style plate.")

elif len(plate) == 7 and plate[:4].isdigit() and plate[4:].isalpha() and plate[4:].isupper():
    print(f"{plate} is a valid newer style plate.")

else:
    print(f"{plate} is not a valid plate.")
