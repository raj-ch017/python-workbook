"""

Exercise 58: Grade Points to Letter Grade

Now do Exercise 57 in reverse. Read a number of grade points and print the letter grade. A
value between two grades should be rounded to the closest one, and 4.0 or more is an A+.

"""

points = float(input("Enter the grade points: "))

if points >= 4.0:
    grade = "A+"
elif points >= 3.85:
    grade = "A"
elif points >= 3.5:
    grade = "A-"
elif points >= 3.15:
    grade = "B+"
elif points >= 2.85:
    grade = "B"
elif points >= 2.5:
    grade = "B-"
elif points >= 2.15:
    grade = "C+"
elif points >= 1.85:
    grade = "C"
elif points >= 1.5:
    grade = "C-"
elif points >= 1.15:
    grade = "D+"
elif points >= 0.5:
    grade = "D"
else:
    grade = "F"

print(f"{points} grade points is closest to {grade}")
