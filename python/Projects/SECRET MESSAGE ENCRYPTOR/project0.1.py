import random

# Computer 1 se 10 ke beech ek random number chunega
secret_number = random.randint(1, 10)
attempts = 0

print("1 se 10 ke beech ka number guess karein!")

while True:
    guess = int(input("Apna guess likhein: "))
    attempts += 1

    if guess < secret_number:
        print("Thoda bada number try karein!")
    elif guess > secret_number:
        print("Thoda chhota number try karein!")
    else:
        print(f"Badhai ho! Aapne {attempts} attempts mein sahi number ({secret_number}) pehchan liya.")
        break
