"""

Exercise 10: Pythagorean Theorem

In a right triangle, the longest side is called the hypotenuse. If the two shorter sides
have lengths a and b, its length c is:

    c = sqrt(a ** 2 + b ** 2)

Read the two shorter sides and print the hypotenuse. Sides of 3 and 4 make a good test,
because the answer should be exactly 5.

"""

side_1 = float(input("Enter length of side 1: "))
side_2 = float(input("Enter length of side 2: "))

hypotenuse = ((side_1 ** 2) + (side_2 ** 2)) ** 0.5

print("For a triangle with side lengths {} and {}, the hypotenuse is {}".format(side_1, side_2, hypotenuse))