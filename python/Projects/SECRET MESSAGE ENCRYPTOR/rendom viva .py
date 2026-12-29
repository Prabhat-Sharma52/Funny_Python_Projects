import time
import random

# List of health and motivational tips
health_tips = [
    "20-20-20 Rule: Look 20 feet away for 20 seconds to relax your eyes.",
    "Drink a glass of water! Hydration is essential to keep your brain sharp.",
    "Stand up from your chair and do some light stretching for 1 minute.",
    "Take a deep breath: Inhale for 4 seconds, hold for 4 seconds, and exhale for 4 seconds."
]

def smart_reminder():
    print("==========================================")
    print("   SMART STUDY & HEALTH REMINDER APP      ")
    print("==========================================")
    
    # Ask the user for time (in minutes) and rounds
    try:
        minutes = float(input("After how many minutes do you want a break reminder? (e.g., 0.1 or 25): "))
        total_rounds = int(input("How many rounds do you want to do? (e.g., 2): "))
    except ValueError:
        print("Please enter a valid number!")
        return

    seconds = minutes * 60

    for current_round in range(1, total_rounds + 1):
        print(f"\n[Round {current_round}/{total_rounds}] Study started! Timer is running...")
        
        # Wait for the specified time
        time.sleep(seconds)
        
        # Show alert message and a random tip
        print("\a") # For system beep sound
        print("******************************************")
        print(f"⏰ Time's up! (Round {current_round} completed)")
        print("💡 Tip:", random.choice(health_tips))
        print("******************************************")
        
        if current_round < total_rounds:
            input("Press Enter to start the next round...")

    print("\n🎉 Awesome! You have completed all your study rounds.")

# Start the program
if __name__ == "__main__":
    smart_reminder()
    