import random
import sys
import time
from english_words import get_english_words_set


random_set = [1, 2, 3, 4, 5, 6]
word_to_guess = []
underscore = []
penalties = 0
trash_letter = []
total_score = 0
       

def random_return(x):
    return random.choice(x)

def import_pip_library():
    english_test = list(get_english_words_set(["web2"], lower=True))
    return random_return(english_test)
   
def random_word_to_list(word):
    for char in word:
        word_to_guess.append(char)

def underscore_append(s):
    len_of_s = len(s)
    underscored_word = "_" * len_of_s
    for u in underscored_word:
        underscore.append(u)

def print_underscore_lib(x):
    for u in x:
        print(f" {u} ", end='')
    print("\n")

def prompt():
    return input("Guess a letter:  \n\n")

word = import_pip_library()
random_word_to_list(word)    
underscore_append(word)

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
#print(word_to_guess)

        
while "_" in underscore:
    print_underscore_lib(underscore)
    print(f"Penalty points = {penalties}\n")
    print(f"Trash letters: {trash_letter}\n")
    letter = prompt()
    if letter == word:
        print("Well done!")
        sys.exit()

    elif len(letter) == len(word) and letter != word:
        penalties += 6
        if penalties >= 12:
            print("you loose!")
            print(f"The word was:{word}")
            sys.exit()
    elif letter not in word_to_guess:
        penalties += 1
        trash_letter.append(letter)
        if penalties >= 12:
            print("You loose!")
            print(f"The word was:{word}")
            sys.exit()
            
    else:
        for char in range(len(word_to_guess)):
            if word_to_guess[char] == letter:
                underscore[char] = word_to_guess[char]
               

if "_" not in underscore:
    print_underscore_lib(underscore)

    print("\n")
    print("Well done!")
