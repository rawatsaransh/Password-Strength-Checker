from checker import(check_uppercase,check_digits,check_lowercase,check_special_characters)
import math

def calculate_entropy(password):
    length=len(password)
    r=0

    if check_uppercase(password):
        r += 26

    if check_lowercase(password):
        r += 26

    if check_digits(password):
        r += 10

    if check_special_characters(password):
        r += 8

    if r==0:
        return 0

    return length*math.log2(r)





