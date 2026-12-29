import string

def check_password_strength():
    print("==========================================")
    print("     PASSWORD STRENGTH ANALYZER TOOL      ")
    print("==========================================")
    
    password = input("Enter a password to test: ")
    score = 0
    feedback = []

    # Check length
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Make it at least 8 characters long.")

    # Check uppercase letters
    if any(char.isupper() for char in password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter (A-Z).")

    # Check lowercase letters
    if any(char.islower() for char in password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter (a-z).")

    # Check digits
    if any(char.isdigit() for char in password):
        score += 1
    else:
        feedback.append("Include at least one number (0-9).")

    # Check special characters
    if any(char in string.punctuation for char in password):
        score += 1
    else:
        feedback.append("Use at least one special character (@, #, $, %, etc.).")

    # Display Result
    print("\n--- Analysis Result ---")
    if score == 5:
        print("🟢 Strength: VERY STRONG! Your password is secure.")
    elif score >= 3:
        print("🟡 Strength: MODERATE. Good, but can be improved.")
    else:
        print("🔴 Strength: WEAK! Easy to hack.")

    if feedback:
        print("\nSuggestions to improve:")
        for tip in feedback:
            print(f"- {tip}")

if __name__ == "__main__":
    check_password_strength()
