"""

Exercise 32: Celsius to Fahrenheit and Kelvin

Read a temperature in degrees Celsius, and print it in degrees Fahrenheit and in kelvins.
Look up the conversions if you need them.

"""

temp_C = float(input("Enter the temperature in degree Celsius: "))

temp_F = (temp_C * 1.8) + 32
print("{} deg C = {} deg F".format(temp_C,temp_F))

temp_K = temp_C + 273.15
print(f"{temp_C} deg C = {temp_K:.2f} K")

