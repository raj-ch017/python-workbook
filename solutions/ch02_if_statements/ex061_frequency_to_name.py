"""

Exercise 61: Frequency to Name

Electromagnetic radiation is divided into seven types by its frequency. In this table, 3e9
means 3 * 10 ** 9:

    Radiation           From (Hz)   To below (Hz)
    -----------------   ---------   -------------
    Radio waves                     3e9
    Microwaves          3e9         3e12
    Infrared light      3e12        4.3e14
    Visible light       4.3e14      7.5e14
    Ultraviolet light   7.5e14      3e17
    X-rays              3e17        3e19
    Gamma rays          3e19

Read a frequency, and print a message with the name of that type of radiation.

"""

user_in = float(input("Enter the frequency in Hz: "))

if user_in < (3 * 10 ** 9):
    print("Frequency of {} Hz belongs to Radio waves".format(user_in))

elif user_in >= (3 * 10 ** 9) and user_in < (3 * 10 ** 12):
    print("Frequency of {} Hz belongs to Microwaves".format(user_in))

elif user_in >= (3 * 10 ** 12) and user_in < (4.3 * 10 ** 14):
    print("Frequency of {} Hz belongs to Infrared".format(user_in))

elif user_in >= (4.3 * 10 ** 14) and user_in < (7.5 * 10 ** 14):
    print("Frequency of {} Hz belongs to Visible Light".format(user_in))

elif user_in >= (7.5 * 10 ** 14) and user_in < (3 * 10 ** 17):
    print("Frequency of {} Hz belongs to Ultraviolet light".format(user_in))

elif user_in >= (3 * 10 ** 17) and user_in < (3 * 10 ** 19):
    print("Frequency of {} Hz belongs to X-rays".format(user_in))

elif user_in >= (3 * 10 ** 19):
    print("Frequency of {} Hz belongs to Gamma rays".format(user_in))
