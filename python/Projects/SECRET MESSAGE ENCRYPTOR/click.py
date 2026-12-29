def clickbait_detector():
    print("==========================================")
    print("     CLICKBAIT & FAKE NEWS DETECTOR       ")
    print("==========================================")
    
    trigger_words = [
        "shocking", "unbelievable", "secret", "miracle", "you won't believe",
        "100% guaranteed", "doctors hate", "exposed", "urgent", "free money"
    ]
    
    headline = input("Enter a news headline or message to check: ").lower()
    found_triggers = [word for word in trigger_words if word in headline]
    
    # Check for excessive exclamation marks or all caps
    exclamation_count = headline.count("!")
    
    print("\n--- Scan Report ---")
    if found_triggers or exclamation_count >= 2:
        print("🚨 Warning: High chance of CLICKBAIT or FAKE NEWS!")
        if found_triggers:
            print(f"Suspicious words found: {', '.join(found_triggers)}")
        if exclamation_count >= 2:
            print("Reason: Excessive use of exclamation marks (!).")
    else:
        print("✅ Looks Safe: This headline appears normal and factual.")

if __name__ == "__main__":
    clickbait_detector()
