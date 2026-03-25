import random
import string

lowercase_letters = string.ascii_lowercase
uppercase_letters = string.ascii_uppercase
digits = string.ascii_uppercase
special_chars = "!@#$%^&*()_+-{}[]|:;.<>?"

def generate_password(length):
    all_chars = lowercase_letters + uppercase_letters + digits + special_chars
    password = ""
    for _ in range(length):
        password += random.choice(all_chars)

    return password

print(generate_password(10))