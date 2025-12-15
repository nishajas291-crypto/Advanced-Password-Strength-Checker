import re
import sys
from colorama import Fore, Style, init

init()

# ---------- BANNER ----------
def banner():
    print(Fore.GREEN + r"""
  ____                                   _ 
 |  _ \ __ _ ___ _____      _____  _ __ | |
 | |_) / _` / __/ __\ \ /\ / / _ \| '_ \| |
 |  __/ (_| \__ \__ \\ V  V / (_) | | | |_|
 |_|   \__,_|___/___/ \_/\_/ \___/|_| |_(_)

      PASSWORD STRENGTH CHECKER TOOL  v1.1
          Developed by Jas Nisha
================================================
""" + Style.RESET_ALL)

# ---------- ADVANCED RULE FUNCTIONS ----------

# Numeric sequence: 1234
def has_numeric_sequence(password):
    for i in range(len(password) - 3):
        part = password[i:i+4]
        if part.isdigit() and part in "0123456789":
            return True
    return False

# Alphabet sequence: abcd
def has_alpha_sequence(password):
    password = password.lower()
    for i in range(len(password) - 3):
        part = password[i:i+4]
        if part.isalpha() and part in "abcdefghijklmnopqrstuvwxyz":
            return True
    return False

# Keyboard pattern: qwerty
def has_keyboard_pattern(password):
    keyboard_patterns = ["qwerty", "asdf", "zxcv"]
    password = password.lower()
    for pattern in keyboard_patterns:
        if pattern in password:
            return True
    return False

# ---------- PASSWORD CHECK ----------
def check_password(password):

    if len(password) < 12:
        print(Fore.RED + "❌ Password should have at least 12 characters" + Style.RESET_ALL)

    elif re.search("[!@#$%^&*]", password) is None:
        print(Fore.RED + "❌ Password must contain at least 1 special character" + Style.RESET_ALL)

    elif re.search("[a-z]", password) is None:
        print(Fore.RED + "❌ Password must contain at least 1 lowercase letter" + Style.RESET_ALL)

    elif re.search("[A-Z]", password) is None:
        print(Fore.RED + "❌ Password must contain at least 1 uppercase letter" + Style.RESET_ALL)

    elif re.search("[0-9]", password) is None:
        print(Fore.RED + "❌ Password must contain at least 1 number" + Style.RESET_ALL)

    elif has_numeric_sequence(password):
        print(Fore.RED + "❌ Numeric sequence (1234) not allowed" + Style.RESET_ALL)

    elif has_alpha_sequence(password):
        print(Fore.RED + "❌ Alphabet sequence (abcd) not allowed" + Style.RESET_ALL)

    elif has_keyboard_pattern(password):
        print(Fore.RED + "❌ Keyboard pattern (qwerty) not allowed" + Style.RESET_ALL)

    else:
        print(Fore.GREEN + "✅ Strong & Secure Password" + Style.RESET_ALL)

# ---------- MAIN ----------
def main():
    banner()

    # CLI argument support
    if len(sys.argv) == 2:
        password = sys.argv[1]
    else:
        password = input("Enter password : ")

    check_password(password)

if __name__ == "__main__":
    main()
