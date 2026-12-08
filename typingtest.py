import random
from random import choice

import time
from time import perf_counter

def first_name():
    while True:
        first_name = input("Whats your first name: ")

        if first_name.isalpha():
            break
        else:
            print("Invalid input must be strings")
        


def last_name():
    while True:
        last_name = input("Whats your first name: ")
        if last_name.isalpha():
            break
        else:
            print("Invalid input must be strings")


def count():
                
    while True:
        try:
            characters = int(input("How many characters you wish to generate: "))
            if characters >= 5 and characters <=15:
                return characters
                
            else:
                print("Error enter number between 5 and 15")
                
        except ValueError:
            print("Invalid must be integer")
new_ch = count()


def character_generation():
    string = "qwertyuiopasdfghjklzxcvbnm1234567890!£$%^&*()[]-=;'#/.,>?~@:{}"
    empty_string = ""
    for i in range(new_ch):
        empty_string = empty_string + choice(string)
    print(empty_string)



def timer():
    start_time = perf_counter()
    character = input("Type the generated characters: ")
    end_time = perf_counter()
    print(end_time - start_time)
    


    
character_generation()


timer()
##count()
##first_name()
##last_name()

