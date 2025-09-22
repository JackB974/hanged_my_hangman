import random
import sys
import time
import datetime
import best_score_cal
import import_text
import score_append
#from english_words import get_english_words_set

# ==> compile / run before i enter sys.arg
word_to_guess = []
underscore = []
penalties = 0
trash_letter = []
scores = []
attempt =  0
best_score = float("+inf")


def random_word_to_list(word):
    for char in word:
        word_to_guess.append(char)
        #print(word_to_guess)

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
    return input("Guess a letter: ")

       
word = import_text.import_text()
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
        attempt += 1
        print("Well done!")
        print(attempt)
        score_append.score_append(attempt)
        best_score_cal.best_score_cal(attempt, best_score)

    elif len(letter) == len(word) and letter != word:
        penalties += 6
        attempt += 1
        if penalties >= 12:
            print("you loose!")
            print(f"The word was:{word}")
            sys.exit()
    elif letter not in word_to_guess:
        penalties += 1
        attempt += 1
        trash_letter.append(letter)
        if penalties >= 12:
            print("You loose!")
            print(f"The word was:{word}")
            sys.exit()
            
    else:
        for char in range(len(word_to_guess)):
            if word_to_guess[char] == letter:
                underscore[char] = word_to_guess[char]
                attempt += 1
               
if "_" not in underscore:
    print_underscore_lib(underscore)
    print("\n")
    print("Well done!")
    score_append.score_append(attempt)
    best_score_cal.best_score_cal(attempt, best_score)


    #else    

    
    
