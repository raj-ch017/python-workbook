"""

Exercise 60: Wavelengths of Visible Light

Visible light has wavelengths from 380 to 750 nanometres. The spectrum has no real borders,
but it is often split into six colours:

    Colour   Wavelength (nm)
    ------   ----------------
    Violet   380 to below 450
    Blue     450 to below 495
    Green    495 to below 570
    Yellow   570 to below 590
    Orange   590 to below 620
    Red      620 to 750

Read a wavelength and print its colour. If it is outside the visible range, print an error
message.

"""

user_in = float(input("Enter the wavelength (in nm): "))

if user_in >= 380 and user_in < 450:
    print("Wavelength {} nm represents Violet!".format(user_in))

elif user_in >= 450 and user_in < 495:
    print("Wavelength {} nm represents Blue!".format(user_in))

elif user_in >= 495 and user_in < 570:
    print("Wavelength {} nm represents Green!".format(user_in))

elif user_in >= 570 and user_in < 590:
    print("Wavelength {} nm represents Yellow!".format(user_in))

elif user_in >= 590 and user_in < 620:
    print("Wavelength {} nm represents Orange!".format(user_in))

elif user_in >= 620 and user_in <= 750:
    print("Wavelength {} nm represents Red!".format(user_in))

else:
    print("Entered wavelength does not belong to visible spectrum.")
