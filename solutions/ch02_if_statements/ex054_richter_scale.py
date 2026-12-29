"""

Exercise 54: Richter Scale

Earthquakes are described by their magnitude on the Richter scale:

    Magnitude       Description
    -------------   -----------
    Below 2         Micro
    2 to below 3    Very minor
    3 to below 4    Minor
    4 to below 5    Light
    5 to below 6    Moderate
    6 to below 7    Strong
    7 to below 8    Major
    8 to below 10   Great
    10 or more      Meteoric

Read a magnitude, and print a message with its description. For example, 5.5 is a moderate
earthquake.

"""

user_in = float(input("Enter the magnitude of earthquake: "))

if user_in < 2.0:
    print("Magnitude {} earthquake is considered to be micro.".format(user_in))

elif user_in < 3.0:
    print("Magnitude {} earthquake is considered to be very minor.".format(user_in))

elif user_in < 4.0:
    print("Magnitude {} earthquake is considered to be minor.".format(user_in))

elif user_in < 5.0:
    print("Magnitude {} earthquake is considered to be light.".format(user_in))

elif user_in < 6.0:
    print("Magnitude {} earthquake is considered to be moderate.".format(user_in))

elif user_in < 7.0:
    print("Magnitude {} earthquake is considered to be strong.".format(user_in))

elif user_in < 8.0:
    print("Magnitude {} earthquake is considered to be major.".format(user_in))

elif user_in < 10.0:
    print("Magnitude {} earthquake is considered to be great.".format(user_in))

else:
    print("Magnitude {} earthquake is considered to be meteoric.".format(user_in))
