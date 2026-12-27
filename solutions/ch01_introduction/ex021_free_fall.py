"""

Exercise 21: Free Fall

How fast is a dropped object moving when it reaches the ground? Read the height it falls
from in metres, and print its final speed in m/s. The object starts at rest (vi = 0), and
the acceleration due to gravity is 9.8 m/s². For a fall of distance d:

    vf = sqrt(vi ** 2 + 2 * a * d)
    
"""

acceleration = 9.8

height = float(input("Enter the height from which the object is dropped: "))

velocity_final = (2 * acceleration * height) ** (0.5)

print(f"The final velocity of the object dropped from {height} m is {velocity_final:.2f} m/s.")