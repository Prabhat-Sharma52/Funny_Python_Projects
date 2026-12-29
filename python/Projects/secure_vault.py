import re

def check_password_strength(password):
    score = 0
    feedback = []

    # Length limit: Kam se kam 8 aur zyada se zyada 16 characters
    if 8 <= len(password) <= 8:
        score += 1
    else:
        feedback.append("Password 4 se 8 characters ke beech hona chahiye.")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Kam se kam ek uppercase letter (A-Z) add karein.")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Kam se kam ek lowercase letter (a-z) add karein.")

    # Number limit: Kam se kam 2 numbers hone chahiye
    numbers = re.findall(r"\d", password)
    if len(numbers) >= 2:
        score += 1
    else:
        feedback.append("Kam se kam 2 numbers (0-9) add karein.")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        feedback.append("Kam se kam ek special character (jaise @, #, $) add karein.")

    if score == 5:
        return "Strong Password", feedback
    elif score >= 3:
        return "Medium Password", feedback
    else:
        return "Weak Password", feedback

user_password = input("Apna password enter karein: ")
strength, tips = check_password_strength(user_password)

print(f"\nStrength: {strength}")
for tip in tips:
    print(f"- {tip}")
