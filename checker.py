import re

def calculate_score(password):
    score = 0

    length=check_length(password)
    if length:
        score += 1

    upper=check_uppercase(password)
    if upper:
        score += 1

    digits=check_digits(password)
    if digits:
        score += 1

    lower=check_lowercase(password)
    if lower:
        score += 1

    special_char=check_special_characters(password)
    if special_char:
        score += 1

    return score,upper,lower,digits,special_char



def check_length(password):
    return len(password)>=8

def check_uppercase(password):
    return bool(re.search(r"[A-Z]", password))

def check_lowercase(password):
    return bool(re.search(r"[a-z]", password))

def check_digits(password):
    return bool(re.search(r"[0-9]", password))

def check_special_characters(password):
    return bool(re.search(r"[!@#$%^&*]", password))

def present_missing(result):
    if result:
        return "✓ Present"
    else:
        return "✗ Missing"

def score_strength(score):
    if score<=1:
        return "LOW"
    elif score<=3:
        return "MEDIUM"
    else:
        return "HIGH"





