"""

Exercise 55: Penalties for Speeding

In one region, drivers caught speeding pay a fine and get demerit points on their license.
The fine is the number of km/h over the limit multiplied by a rate, and the rate rises with
the speed:

    Over the limit by   Fine per km/h
    -----------------   -------------
    1 to 19 km/h        $3.00
    20 to 29 km/h       $4.50
    30 to 49 km/h       $7.00

The points also depend on how far over the limit the driver was, but with different ranges:

    Over the limit by   Demerit points
    -----------------   --------------
    1 to 15 km/h        0
    16 to 29 km/h       3
    30 to 49 km/h       4

At 50 km/h or more over the limit, the driver gets 6 points and has to go to court, where a
judge sets the fine.

Read how far over the speed limit someone was driving, and print the fine and the points. For
example, 25 km/h over costs $112.50 and 3 points. Give a suitable message for 50 or more, and
for 0 or less, which means that the driver wasn't speeding.

Note: Since the table only covers whole numbers, I am reading the speed as an integer.

"""

fine_amount = 0
demerit_points = 0

speed = int(input("Enter speed exceeded by driver: "))

if speed <= 0:

    print("The driver wasn't speeding.")

elif speed >= 50:

    demerit_points = 6
    print(f"For exceeding the speed by {speed} km/hr, the driver has {demerit_points} demerit points. Fine will be set by the court.")

else:
    if speed <= 19:
    
        fine_amount = 3 * speed
    
        if speed > 15:
            demerit_points = 3
    
    elif speed <= 29:
    
        fine_amount = 4.5 * speed
        demerit_points = 3
    
    elif speed <= 49:
    
        fine_amount = 7 * speed
        demerit_points = 4
    
    print(f"For exceeding the speed by {speed:.2f} km/hr, the driver has a fine of ${fine_amount:.2f} and {demerit_points} demerit points.")
