# author: @raj-ch017

"""
Exercise 113: Random Password

Write a function that generates a random password. The password should have a random length of
between 7 and 10 characters. Each character should be randomly selected from positions 33 to
126 in ASCII table. Your function will not take any parameters. It will return the randomly
generated password as its only result.
Display the randomly generated password in your file's main program. 

"""

import random 

def passwordGenerator():
    pass_length = random.randint(7,10)
    out_str = ""
    for i in range(0,pass_length):
        rand_val = random.randint(33,126)
        out_str = out_str + chr(rand_val)
    return out_str

def main():
        result = passwordGenerator()
        print("Your randomly generated password is: ",result)
        print("The length of your password is {} ".format(len(result)))

if __name__ == "__main__":
    main()
