"""
This exercise stub and the test suite contain several enumerated constants.

Enumerated constants can be done with a NAME assigned to an arbitrary,
but unique value. An integer is traditionally used because it’s memory
efficient.
It is a common practice to export both constants and functions that work with
those constants (ex. the constants in the os, subprocess and re modules).

You can learn more here: https://en.wikipedia.org/wiki/Enumerated_type
"""

# Possible sublist categories.
# Change the values as you see fit.
SUBLIST = 3
SUPERLIST = 4
EQUAL = 2
UNEQUAL = 1





def sublist(list_one, list_two):

    a = len(list_one)
    b = len(list_two)



    
    if list_one == list_two:
        return EQUAL
    elif list_one == []:
        return SUBLIST
    if list_two == []:
        return SUPERLIST
    if a > b:
        for i in range(a - b +1):
            if list_one[i : i +b] == list_two:
                return SUPERLIST
    if b > a:
        for i in range(b - a +1):
            if list_two[i : i + a] == list_one:
                return SUBLIST
    return UNEQUAL