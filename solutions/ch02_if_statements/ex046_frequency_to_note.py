"""

Exercise 46: Frequency to Note

Now do Exercise 45 in reverse. Read a frequency. If it is within 1 Hz of a note in the table,
print the name of that note. If not, say that it doesn't match a known note. Only these seven
notes count, so the other octaves can be ignored.

    Note   Frequency (Hz)
    ----   --------------
    C4     261.63
    D4     293.66
    E4     329.63
    F4     349.23
    G4     392.00
    A4     440.00
    B4     493.88

"""

user_freq = float(input("Enter the frequency of any note: "))

if user_freq > 494.88:
    print("No corresponding middle note found!")

elif user_freq >= 492.88 and user_freq <= 494.88:
    print("Frequency {} Hz has the corresponding note: B4".format(user_freq))

elif user_freq >= 439.00 and user_freq <= 441.00:
    print("Frequency {} Hz has the corresponding note: A4".format(user_freq))

elif user_freq >= 391.00 and user_freq <= 393.00:
    print("Frequency {} Hz has the corresponding note: G4".format(user_freq))

elif user_freq >= 348.23 and user_freq <= 350.23:
    print("Frequency {} Hz has the corresponding note: F4".format(user_freq))

elif user_freq >= 328.63 and user_freq <= 330.63:
    print("Frequency {} Hz has the corresponding note: E4".format(user_freq))

elif user_freq >= 292.66 and user_freq <= 294.66:
    print("Frequency {} Hz has the corresponding note: D4".format(user_freq))

elif user_freq >= 260.63 and user_freq <= 262.63:
    print("Frequency {} Hz has the corresponding note: C4".format(user_freq))

else:
    print("No corresponding middle note found!")
