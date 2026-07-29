from checker import(present_missing, score_strength, calculate_score)
from entropy import calculate_entropy
from cracktime import calculate_crack_time
from breach import breach_check


password = input("Enter your password:")
if not password.strip():
    print("Password Empty")
    exit()

score,upper,lower,digits,special_char = calculate_score(password)

print("=" * 80)
print("PASSWORD SECURITY REPORT".center(80))
print("=" * 80)

print("Password Length           :", len(password),"characters (Requirement: ≥ 8 characters)")
print("Uppercase Letters         :", present_missing(upper))
print("Lowercase Letters         :", present_missing(lower))
print("Special Characters        :", present_missing(special_char))
print("Digits                    :", present_missing(digits))
print()
print("-" * 80)
print()
print(f"Password Score            : {score}/5")
print(f"Password Strength         : {score_strength(score)}")
print()
print("-" * 80)

entropy = calculate_entropy(password)
print()
print(f"Entropy                    : {entropy:.2f} Bits")
print()

years,days,hours,minutes,seconds = calculate_crack_time(entropy)
print(f"Estimated crack time        : {years}years,{days}days,{hours}hours,{minutes}minutes,{seconds:.2f}seconds")
print()
print("-"*80)
print()

is_breached= breach_check(password)

if is_breached:
    print("Comman Password         : Yes")
else:
    print("Comman Password         : No")

print()

if is_breached:
    print("Breach Status          : UNSAFE")
    print("Password was found in known breaches.")
else:
    print("Breach Status          : SAFE")
    print("Password was not found in the local password database.")

print("="*80)
