# author: @raj-ch017

"""
Exercise 115: Check a Password

In this exercise you will write a function that determines whether or not a password is good.
We will define a good password to be a one that is at least 8 characters long and contains
at least one uppercase letter, at least one lowercase letter and at least one number. 

Your function should return true if the password passed to it as it's only parameter is good.
Otherwise it should return false. Include a main program that reads a password from the user
and reports whether or not it is good. 

"""

num_list = ["0","1","2","3","4","5","6","7","8","9"]
letter_list = []

for i in range(65,91):
    letter_list.append(chr(i))


def checkPassword(in_str):

    upper_count = 0
    low_count = 0
    num_count = 0

    if len(in_str) < 8:
        return False
    else:
        for char in in_str:
            if char in num_list:
                num_count += 1
            elif char.islower() and char.upper() in letter_list:
                low_count += 1
            elif char in letter_list:
                upper_count += 1
    if num_count >= 1 and low_count >= 1 and upper_count >= 1:
        return True

def main():
    user_in = input("Enter your password: ")
    result = checkPassword(user_in)

    if result == True:
        print("You have a strong password.")
    else:
        print("Your password is weak.")

if __name__ == "__main__":
    main()

