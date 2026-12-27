"""

Exercise 19: Heat Capacity

The specific heat capacity C of a material is the energy needed to warm one gram of it by
one degree Celsius. For a mass of m grams and a temperature change of dT degrees, the
total energy is:

    q = m * C * dT

For water, C is 4.186 J/(g °C). Read a mass of water and a temperature change, and print
the energy that has to be added or removed.

Then extend the program to print what heating the water costs. Electricity is sold by the
kilowatt-hour (1 kWh = 3,600,000 J); take the price as 8.9 cents per kilowatt-hour. Use
it to find the cost of boiling the water for one cup of tea.

"""

vol = float(input("Enter the volume of water (in ml): "))
temp_change = float(input("Enter the change in temperature: "))

spec_heat = 4.186

energy = vol * temp_change * spec_heat

print(f"Energy: {energy:.3f} joules (positive = added, negative = removed)")

energy_kwhr = max(energy, 0) / (3.6 * 10**6)
cost = 8.9 * energy_kwhr

# we are only meant to print the cost of heating if energy needs to be added
# in the case of cooling, cost is kept to be 0.00 cents
print(f"The cost of heating {vol} ml of water is {cost:.2f} cents")


