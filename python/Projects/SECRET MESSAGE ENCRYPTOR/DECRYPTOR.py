def cipher_text(text, shift, mode):
    result = ""
    if mode == "decrypt":
        shift = -shift

    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            # Shift character within 26 letters
            shifted_char = chr((ord(char) - base + shift) % 26 + base)
            result += shifted_char
        else:
            result += char
    return result

def secret_messenger():
    print("==========================================")
    print("    SECRET MESSAGE ENCRYPTOR/DECRYPTOR    ")
    print("==========================================")
    
    choice = input("Type 'encrypt' to hide a message or 'decrypt' to unlock it: ").strip().lower()
    
    if choice not in ['encrypt', 'decrypt']:
        print("Invalid choice! Please restart and type 'encrypt' or 'decrypt'.")
        return

    message = input("Enter your message: ")
    try:
        secret_key = int(input("Enter a secret shift number (e.g., 3, 5, 7): "))
    except ValueError:
        print("Key must be a number!")
        return

    output = cipher_text(message, secret_key, choice)
    
    print("\n------------------------------------------")
    print(f"Result ({choice.upper()}ED): {output}")
    print("------------------------------------------")

if __name__ == "__main__":
    secret_messenger()
