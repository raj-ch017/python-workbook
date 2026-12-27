"""

Exercise 30: Body Mass Index

Read a person's height and weight, then calculate and print their body mass index (BMI).
Pick the formula that matches the units you ask for.

    Height in inches, weight in pounds:       BMI = weight / (height * height) * 703
    Height in metres, weight in kilograms:    BMI = weight / (height * height)
    
"""

height = float(input("Please enter the height (in meter): "))
weight = float(input("Please enter the weight (in kgs): "))

index = (weight) / (height ** 2)

print("Height: {} m \nWeight: {} kg".format(height, weight))
print(f"BMI: {index:.2f}")