"""

Exercise 50: What Color is that Square?

Each square on a chessboard is named with a letter for its column (a to h) and a number for
its row (1 to 8). The square a1 is black, and the colours alternate from there in both
directions.

Read the name of a square and print its colour. Use an if statement to find out which colour
the column starts with, then the remainder operator to find the colour in that row. For
example, a1 is black and d5 is white. You can assume that the square is a valid one.

"""

user_in = input("Enter a position on the chessboard: ")
col_value = user_in[0]
row_value = user_in[1:]

if (col_value in "aceg" and row_value in "1357") or (col_value in "bdfh" and row_value in "2468"):

    print(f"Position {user_in} is black")

else:

    print(f"Position {user_in} is white")
