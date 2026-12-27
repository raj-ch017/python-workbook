"""

Exercise 22: Ideal Gas Law

The ideal gas law describes roughly how the pressure, volume and temperature of a gas are
related:

    P * V = n * R * T

P is the pressure in kilopascals, V the volume in litres, n the amount of gas in moles, R
the ideal gas constant (8.314 L kPa/(mol K)) and T the temperature in kelvins.

Read the pressure, volume and temperature, and print the amount of gas in moles. Test the
program on a scuba tank: 12 litres of gas at 20,000 kilopascals and room temperature,
about 20 degrees Celsius. To convert Celsius to kelvins, add 273.15.

"""

gas_const = 8.314

pressure = float(input("Enter the pressure of the gas (in kilopascals): "))
volume = float(input("Enter the volume of the gas (in litres): "))
temp = float(input("Enter the temperature of the gas (in Kelvin): "))

moles = (pressure * volume) / (gas_const * temp)

print(f"\nPressure: {pressure:.2f} kilopascals")
print(f"Volume: {volume:.2f} litres")
print(f"Temperature: {temp:.2f} kelvin")
print(f"Amount of moles: {moles:.2f}")
