"""

Exercise 49: Birthstones

By tradition, each month of the year has one or more gemstones, called birthstones. This is
the list from the Gemological Institute of America:

    Month       Birthstones
    ---------   -----------------------------
    January     Garnet
    February    Amethyst
    March       Aquamarine, Bloodstone
    April       Diamond
    May         Emerald
    June        Pearl, Alexandrite, Moonstone
    July        Ruby
    August      Peridot, Spinel, Sardonyx
    September   Sapphire
    October     Opal, Tourmaline
    November    Topaz, Citrine
    December    Tanzanite, Turquoise, Zircon

Read a month and print its birthstone or birthstones. If the month isn't valid, print an
error message.

"""

user_month = input("Enter birth month: ")

if user_month.lower() == "january":
    print(f"The month of {user_month} has the following stone associated with it: Garnet")

elif user_month.lower() == "february":
    print(f"The month of {user_month} has the following stone associated with it: Amethyst")

elif user_month.lower() == "march":
    print(f"The month of {user_month} has the following stone associated with it: Aquamarine, Bloodstone")

elif user_month.lower() == "april":
    print(f"The month of {user_month} has the following stone associated with it: Diamond")

elif user_month.lower() == "may":
    print(f"The month of {user_month} has the following stone associated with it: Emerald")

elif user_month.lower() == "june":
    print(f"The month of {user_month} has the following stone associated with it: Pearl, Alexandrite, Moonstone")

elif user_month.lower() == "july":
    print(f"The month of {user_month} has the following stone associated with it: Ruby")

elif user_month.lower() == "august":
    print(f"The month of {user_month} has the following stone associated with it: Peridot, Spinel, Sardonyx")

elif user_month.lower() == "september":
    print(f"The month of {user_month} has the following stone associated with it: Sapphire")

elif user_month.lower() == "october":
    print(f"The month of {user_month} has the following stone associated with it: Opal, Tourmaline")

elif user_month.lower() == "november":
    print(f"The month of {user_month} has the following stone associated with it: Topaz, Citrine")

elif user_month.lower() == "december":
    print(f"The month of {user_month} has the following stone associated with it: Tanzanite, Turquoise, Zircon")

else:
    print("Invalid month entered")
