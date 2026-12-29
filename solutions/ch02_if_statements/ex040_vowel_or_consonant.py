"""

Exercise 40: Vowel or Consonant

Read a letter of the alphabet and say what kind of letter it is. The letters a, e, i, o,
and u are vowels. For y, say that it is sometimes a vowel and sometimes a consonant. Every
other letter is a consonant.

"""

letter = input("Enter a letter: ").lower()

if letter == 'a' or letter == 'e' or letter == 'i' or letter == 'o' or letter == 'u':
    print("The entered letter '{}' is a vowel".format(letter))

elif letter == 'y':
    print("'{}' is sometimes a vowel, sometimes a consonant".format(letter))

else:
    print("The entered letter {} is a consonant".format(letter))
