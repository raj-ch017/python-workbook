"""

Exercise 53: Chinese Zodiac

The Chinese zodiac gives each year an animal, in a cycle that repeats every 12 years:

    Year   Animal
    ----   -------
    2024   Dragon
    2025   Snake
    2026   Horse
    2027   Sheep
    2028   Monkey
    2029   Rooster
    2030   Dog
    2031   Pig
    2032   Rat
    2033   Ox
    2034   Tiger
    2035   Hare

So 2036 is a year of the dragon again, and 2023 was a year of the hare. Read a year and print
its animal. The program should work for any year from 0 onwards, not only those in the table.

"""

#even_zodiac = ["Dragon","Horse","Monkey","Dog","Rat","Tiger"]
#odd_zodiac = ["Snake","Sheep","Rooster","Pig","Ox","Hare"]

user_year = int(input("Enter the year of birth: "))
val = user_year % 12

if val == 0:
    print("Year {} has zodiac Monkey!".format(user_year))
    
elif val == 1:
    print("Year {} has zodiac Rooster!".format(user_year))
    
elif val == 2:
    print("Year {} has zodiac Dog!".format(user_year))
    
elif val == 3:
    print("Year {} has zodiac Pig!".format(user_year))
    
elif val == 4:
    print("Year {} has zodiac Rat!".format(user_year))
    
elif val == 5:
    print("Year {} has zodiac Ox!".format(user_year))
    
elif val == 6:
    print("Year {} has zodiac Tiger!".format(user_year))
    
elif val == 7:
    print("Year {} has zodiac Hare!".format(user_year))
    
elif val == 8:
    print("Year {} has zodiac Dragon!".format(user_year))
    
elif val == 9:
    print("Year {} has zodiac Snake!".format(user_year))
    
elif val == 10:
    print("Year {} has zodiac Horse!".format(user_year))
    
elif val == 11:
    print("Year {} has zodiac Sheep!".format(user_year))
