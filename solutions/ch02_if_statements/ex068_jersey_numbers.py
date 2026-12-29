"""

Exercise 68: Jersey Numbers

In American football, a player's jersey number gives a clue to their position. These were the
NFL's numbers in the 2020 season:

    Position                Side      Numbers
    ---------------------   -------   ------------
    Quarterback             Offense   1-19
    Punter or placekicker   Offense   1-19
    Wide receiver           Offense   10-19, 80-89
    Running back            Offense   20-49
    Tight end               Offense   40-49, 80-89
    Offensive lineman       Offense   50-79
    Defensive back          Defense   20-49
    Defensive lineman       Defense   50-79, 90-99
    Linebacker              Defense   40-59, 90-99

Read a player's number and whether they play on the offense or the defense. Print every
position they could be playing. For example, number 44 on the offense is a running back or a
tight end, and number 77 on the defense is a defensive lineman.

Print an error message if the side isn't the offense or the defense, if the number isn't
between 1 and 99, or if no position on that side uses the number.

"""

number = int(input("Enter the jersey number: "))
side = input("Enter the side (offense or defense): ").lower()

if side != "offense" and side != "defense":
    print("Error: the side must be offense or defense.")

elif number < 1 or number > 99:
    print("Error: the number must be between 1 and 99.")

elif side == "offense":
    if number >= 90:
        print(f"Error: no position on the offense uses number {number}.")
    else:
        print(f"Number {number} on the offense could be a:")

        if number <= 19:
            print("- Quarterback")
            print("- Punter or placekicker")
        if (number >= 10 and number <= 19) or number >= 80:
            print("- Wide receiver")
        if number >= 20 and number <= 49:
            print("- Running back")
        if (number >= 40 and number <= 49) or number >= 80:
            print("- Tight end")
        if number >= 50 and number <= 79:
            print("- Offensive lineman")

else:
    if number <= 19 or (number >= 80 and number <= 89):
        print(f"Error: no position on the defense uses number {number}.")
    else:
        print(f"Number {number} on the defense could be a:")

        if number <= 49:
            print("- Defensive back")
        if (number >= 50 and number <= 79) or number >= 90:
            print("- Defensive lineman")
        if (number >= 40 and number <= 59) or number >= 90:
            print("- Linebacker")
