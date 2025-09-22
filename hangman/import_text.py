import sys
import random

def random_return(x):
    return random.choice(x)

def import_text():
    if 1 < len(sys.argv) < 3:
        #a = sys.argv[1]
        with open(sys.argv[1]) as t: 
            english_test = t.readlines()
            english_test = [line.rstrip("\n") for line in english_test] #==> remove trailign \n
            #print(english_test)
            return random_return(english_test)
    else:
        print("Incorrect format or missing arg")
        sys.exit() # ==> doesn't work properly