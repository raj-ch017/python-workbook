"""

Exercise 43: Sound Levels

This table gives the sound level of some everyday noises in decibels:

    Noise           Sound level (dB)
    -------------   ----------------
    Jackhammer      130
    Gas lawnmower   106
    Alarm clock     70
    Quiet room      40

Read a sound level. If it matches a noise in the table, print the name of that noise. If it
falls between two of them, say which two. The program should also give a sensible answer for
anything quieter than a quiet room or louder than a jackhammer.

"""

val_a = 130
val_b = 106
val_c = 70
val_d = 40

in_val = float(input("Enter a noise level (in db): "))

if in_val > val_a:
    print("{} db is louder than a jackhammer.".format(in_val))

elif in_val == val_a:
    print("{} db is as loud as a jackhammer.".format(in_val))

elif in_val < val_a and in_val > val_b:
    print("{} db is quieter than a jackhammer but louder than a gas lawnmower.".format(in_val))

elif in_val == val_b:
    print("{} db is as loud as a gas lawnmower.".format(in_val))

elif in_val < val_b and in_val > val_c:
    print("{} db is quieter than a gas lawnmower but louder than an alarm clock.".format(in_val))

elif in_val == val_c:
    print("{} db is as loud as an alarm clock!".format(in_val))

elif in_val < val_c and in_val > val_d:
    print("{} db is quieter than an alarm clock but louder than a quiet room.".format(in_val))

elif in_val == val_d:
    print("{} db is equivalent to a quiet room.".format(in_val))

else:
    print("{} db is quieter than a quiet room!".format(in_val))
