"""

Exercise 31: Wind Chill

Moving air cools warm things faster, so a cold day feels colder when it is windy. The
wind chill index puts a number on this. In 2001, Canada, the UK and the US adopted this
formula, where Ta is the air temperature in degrees Celsius and V is the wind speed in
km/h:

    WCI = 13.12 + 0.6215 * Ta - 11.37 * V ** 0.16 + 0.3965 * Ta * V ** 0.16

Read the temperature and the wind speed, and print the index rounded to the nearest
integer. (The formula is only meant for temperatures of 10 degrees or below and wind
speeds above 4.8 km/h.)

"""

air_temp = float(input("Enter the air temperature: "))
wind_speed = float(input("Enter the wind speed: "))

index = 13.12 + ((0.6215) * air_temp) - ((11.37) * (wind_speed ** 0.16)) + ((0.3965) * air_temp * (wind_speed**0.16))

print(f"For air temperature of {air_temp:.2f} deg C and wind speed {wind_speed:.2f} km/hr, expected wind chill index is {index:.0f}.")
