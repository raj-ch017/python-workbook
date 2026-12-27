# author: @raj-ch017

"""
Exercise 116: Random Good Password

Using your solutions to Exercise 113 and 115, write a program that regenerates a random good
password and displays it. Count and display the number of attempts that were needed before 
a good password was generated. Structure your solution so that it imports the functions 
you wrote previously and then calls them from a function named main in the file that you 
create for this exercise.

"""

#import random
from excer_94 import passwordGenerator
from excer_96 import checkPassword

def main():
    result = False
    count = 0

    while(result != True):
        count += 1
        try_pass = passwordGenerator()
        result = checkPassword(try_pass)
        if result == True:
            print("Your generated password is:",try_pass)
            print("{} tries needed!".format(count))
            

main()
