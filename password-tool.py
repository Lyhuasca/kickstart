"""
Password Strength Checker and Generator
python IDLE
Cease - Saturday 07-11-2026

"""

import math
import os
import secrets
import string

COMMON_FILE = "10k-most-common.txt"

BUILTIN_COMMON = {
    "password", "123456", "12345678", "qwerty", "abc123", "letmein",
    "welcome", "admin", "iloveyou", "monkey", "dragon", "football",
    "password1", "password123", "111111", "123123", "qwerty123",
}

def load_common_passwords():
    common = set(BUILTIN_COMMON)
    if os.path.exists(COMMON_FILE):
        with open(COMMON_FILE,encoding = "utf-8" , errors = "ignore") as f:
            common.update(line.strip().lower() for line in f if line.strip())
    return common

COMMON_PASSWORDS = load_common_passwords()


def charset_size(password):
    pool=0
    if any (c in string.ascii_lowercase for c in password):
        pool+=26
    if any(c in string.ascii_uppercase for c in password):
        pool+=26
    if any(c in string.digits for c in password):
        pool+=10
    if any(c in string.punctuation for c in password):
        pool+=len(string.punctuation)
    return pool


def entropy_bits(password):
    pool = charset_size(password)
    if pool==0:
        return 0.0
    return len(password)*math.log2(pool)


def check_password(password):
    feedback=[]

    if password.lower() in COMMON_PASSWORDS:
        return "Very Weak",0.0,["This is a commonly used password. Attackers try these first."]

    if len(password) <12:
        feedback.append("Use atleast 12 characters.")
    if not any(c in string.ascii_lowercase for c in password):
        feedback.append("Add upper case letters")
    if not any(c in string.ascii_uppercase for c in password):
        feedback.append("Add uppercase letters.")
    if not any(c in string.digits for c in password):
        feedback.append("Add digits.")
    if not any(c in string.punctuation for c in password):
        feedback.append("Add symbols.")
    if len(set(password)) < len(password)/2:
        feedback.append("Too many repeated characters")

    bits = entropy_bits(password)
    if bits < 28:
        label = "VERY WEAK"
    elif bits <36:
        label = "WEAK"
    elif bits < 60:
        label = "FAIR"
    elif bits < 80:
        label = "STRONG"
    else:
        label = "VERY STRONG"

    return label,bits,feedback


def generate_password(length=16,use_symbols=True):
    alphabet = string.ascii_letters + string.digits
    if use_symbols:
        alphabet +=string.punctuation
    return "".join(secrets.choice(alphabet) for _ in range(length))


#  MAIN FUNCTION

def menu():
    while True:
        print("\n=== Password Tool ===")
        print("1. Check a password")
        print("2. Generate a password")
        print("3. Quit")
        choice =input("Choose 1-3 : ").strip()

        if choice == "1":
            pw = input("Enter a test password")
            label,bits,tips = check_password(pw)
            print(f"\nStrength: {label} (~{bits:.0f} bits of entropy)")
            for tip in tips:
                print(f" - {tip}")
        elif choice == "2":
                try:
                    length = int(input("Length (default 16): ") or 16)
                except ValueError:
                    print("Please enter a number.")
                    continue
                symbols = input("Include symbols? (y/n, default y): ").strip().lower() != "n"
                pw  = generate_password(length,symbols)
                label,bits,_ = check_password(pw)
                print(f"\nGenerated :{pw}")
                print(f"Strength: {label} (~{bits: .0f} bits)")

        elif choice =="3":
            print ("BYE")
            break
        else:
            print("Invalid choice")



menu()

