import random
import string

try:
    length = int(input("Enter password length: "))
    characters = string.ascii_letters + string.digits
    password = ''.join(random.choice(characters) for _ in range(length))
    print("Your Password is:", password)
except ValueError:
    print("Please enter a valid number!")
