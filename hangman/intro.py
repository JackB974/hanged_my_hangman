import time


def intro():
    string = "_____\n"
    string2 = "Wanna get hanged? hehe \n"
    for char in string:
        print(char, end='')
        time.sleep(.30)
    print()
    for char in string2:
        print(char, end='')
        time.sleep(.10)
    print()