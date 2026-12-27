"""

Exercise 24: Area of a Triangle (Again)

The area of a triangle can also be found from its three sides, without knowing the
height. With sides s1, s2 and s3, first find s, which is half the perimeter:

    s = (s1 + s2 + s3) / 2
    area = sqrt(s * (s - s1) * (s - s2) * (s - s3))

Read the three side lengths and print the area.

"""

sideA = float(input("Enter length of side A: "))
sideB = float(input("Enter length of side B: "))
sideC = float(input("Enter length of side C: "))

total_s = (sideA + sideB + sideC) / 2

area = (total_s * (total_s - sideA) * (total_s - sideB) * (total_s - sideC)) ** (0.5)

print(f"Area of triangle: {area:.2f} square unit")
