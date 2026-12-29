"""

Exercise 56: Roots of a Quadratic Function

A quadratic function has the form f(x) = a * x ** 2 + b * x + c, where a is not zero. Its
roots are the values of x that make it equal to zero:

    root = (-b ± sqrt(b ** 2 - 4 * a * c)) / (2 * a)

The part inside the square root is called the discriminant, and it shows how many real roots
there are:

- negative: no real roots
- zero: one real root
- positive: two real roots, one using the plus sign and one using the minus sign

Read a, b and c. Print how many real roots the function has, and their values if there are
any.

"""

coef_a = float(input("Enter the value of coefficient 'a': "))
coef_b = float(input("Enter the value of coefficient 'b': "))
coef_c = float(input("Enter the value of coefficient 'c': "))

discriminant = (coef_b ** 2) - (4 * coef_a * coef_c)

if discriminant >= 0:
    positive_root = round(((-1 * coef_b) + (discriminant ** 0.5))/(2 * coef_a), 3)
    negative_root = round(((-1 * coef_b) - (discriminant ** 0.5))/(2 * coef_a), 3)

if discriminant < 0:
    print("The equation has no real roots!")

else:
    if discriminant == 0:
        print("The equation has 1 real root.")
        print("The value of the root is {}".format(positive_root))
    else:
        print("The equation has 2 real roots.")
        print("The value of root 1 is {}".format(positive_root))
        print("The value of root 2 is {}".format(negative_root))
