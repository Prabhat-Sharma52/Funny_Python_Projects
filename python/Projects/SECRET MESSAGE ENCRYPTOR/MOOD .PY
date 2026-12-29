from datetime import datetime

def mood_tracker():
    print("==========================================")
    print("      DAILY MOOD & JOURNAL TRACKER        ")
    print("==========================================")

    print("How are you feeling today?")
    print("1. Happy 😊  2. Productive 🚀  3. Tired 😴  4. Stressed ☹ 5.sad 😢  6.angry 🤬 7.illnes🤧")
    
    mood_map = {"1": "Happy 😊", "2": "Productive 🚀", "3": "Tired 😴", "4": "Stressed 😟" , "5": "sad😢 ","6": "angry🤬"  }
    choice = input("Choose an option (1-6): ").strip()
    
    mood = mood_map.get(choice, "Neutral 😐")
    note = input("Write a short one-line note about your day: ")
    
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"[{timestamp}] Mood: {mood} | Note: {note}\n"
    
    # Save entry to a text file
    with open("mood_log.txt", "a", encoding="utf-8") as file:
        file.write(log_entry)
        
    print("\n✅ Your mood has been saved to 'mood_log.txt'!")
    
    view = input("Do you want to view past entries? (yes/no): ").strip().lower()
    if view == "yes":
        print("\n--- Past Mood Logs ---")
        with open("mood_log.txt", "r", encoding="utf-8") as file:
            print(file.read())
if __name__ == "__main__":
    mood_tracker()
print(" ok!byy🖐")