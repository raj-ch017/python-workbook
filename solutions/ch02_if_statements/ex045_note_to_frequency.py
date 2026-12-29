"""

Exercise 45: Note to Frequency

These are the notes of one octave, starting at middle C, with their frequencies:

    Note   Frequency (Hz)
    ----   --------------
    C4     261.63
    D4     293.66
    E4     329.63
    F4     349.23
    G4     392.00
    A4     440.00
    B4     493.88

First, write a program that reads the name of one of these notes and prints its frequency.

Then extend it to every note from C0 to C8 without adding more cases to the if statement. A
note has twice the frequency of the same note one octave lower. So take the letter and the
octave apart, look up the letter in the table, and divide that frequency by 2 ** (4 - octave).

"""

note = input("Please enter a note: ").upper()

name = note[0]
octave = int(note[1])
freq = 0

if name == "C":
    freq = 261.63
elif name == "D":
    freq = 293.66
elif name == "E":
    freq = 329.63
elif name == "F":
    freq = 349.23
elif name == "G":
    freq = 392.00
elif name == "A":
    freq = 440.00
elif name == "B":
    freq = 493.88
else:
    print(f"{note} is an invalid note")

if freq != 0:
    freq = freq / 2 ** (4 - octave)
    print(f"Note {note} has frequency {freq:.2f} Hz")
