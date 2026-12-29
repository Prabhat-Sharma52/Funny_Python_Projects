import random
import string

print("Password Generator")
length = int(input("Password kitne characters ka chahiye? (jaise 8 ya 12): "))

# Letters, numbers, aur symbols ko milakar ek list banayein
characters = string.ascii_letters + string.digits + string.punctuation

# Random characters chunkar password banayein
password = "".join(random.choice(characters) for _ in range(length))

print(f"Aapka naya password hai: {password}")
