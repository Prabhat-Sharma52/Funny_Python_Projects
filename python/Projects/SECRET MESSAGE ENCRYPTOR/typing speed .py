import time
import random

# List of sentences to test typing speed
sentences = [
    "Python is a simple and powerful programming language.",
    "Practice makes a person perfect in coding.",
    "Always keep learning new skills every single day.",
    "Clean code is easy to read and understand."
]

def typing_speed_test():
    print("==========================================")
    print("      TYPING SPEED & ACCURACY TESTER      ")
    print("==========================================")
    
    # Pick a random sentence
    target_sentence = random.choice(sentences)
    
    print("\nType the following sentence as fast as you can:\n")
    print(f"👉 \"{target_sentence}\"\n")
    
    input("Press Enter when you are ready to start...")
    
    # Record start time
    start_time = time.time()
    
    # Get user input
    typed_sentence = input("\nStart typing: ")
    
    # Record end time
    end_time = time.time()
    
    # Calculate time taken in seconds and minutes
    time_taken = end_time - start_time
    minutes = time_taken / 60
    
    # Calculate Words Per Minute (WPM)
    word_count = len(typed_sentence.split())
    wpm = round(word_count / minutes) if minutes > 0 else 0
    
    # Calculate Accuracy
    correct_chars = 0
    for i in range(min(len(target_sentence), len(typed_sentence))):
        if target_sentence[i] == typed_sentence[i]:
            correct_chars += 1
            
    accuracy = round((correct_chars / len(target_sentence)) * 100)
    
    # Show Results
    print("\n==========================================")
    print("                 RESULTS                  ")
    print("==========================================")
    print(f"⏱️  Time Taken : {round(time_taken, 2)} seconds")
    print(f"🚀 Typing Speed: {wpm} WPM (Words Per Minute)")
    print(f"🎯 Accuracy    : {accuracy}%")
    print("==========================================")

# Start the program
if __name__ == "__main__":
    typing_speed_test()
