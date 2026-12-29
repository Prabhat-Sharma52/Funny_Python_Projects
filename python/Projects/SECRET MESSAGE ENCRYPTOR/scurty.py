
import random

def otp_verification_system():
    # 6-digit ka random OTP generate karna
    otp = random.randint(100000, 999999)
    print(f"Aapka OTP hai: {otp} (Testing ke liye screen par dikhaya gaya hai)")

    max_attempts = 3
    attempts = 0

    while attempts < max_attempts:
        user_input = input("\nApna 6-digit OTP enter karein: ")

        # Check karna ki user ne sirf number hi dala hai
        if not user_input.isdigit():
            print("Galti: Sirf numbers enter karein.")
            continue

        if int(user_input) == otp:
            print("Success! OTP verify ho gaya hai. Login successful.")
            return
        else:
            attempts += 1
            bache_hue = max_attempts - attempts
            if bache_hue > 0:
                print(f"Galat OTP! Aapke paas {bache_hue} chance aur bache hain.")
            else:
                print("Account Locked! Aapne 3 baar galat OTP dala hai.")

otp_verification_system()
