def similarity_checker():
    print("==========================================")
    print("     TEXT SIMILARITY / COPY DETECTOR      ")
    print("==========================================")
    
    text1 = input("Enter First Text / Paragraph:\n").lower()
    text2 = input("\nEnter Second Text / Paragraph:\n").lower()
    
    # Convert text into sets of unique words
    words1 = set(text1.split())
    words2 = set(text2.split())
    
    if not words1 or not words2:
        print("Both texts must contain at least one word.")
        return

    common_words = words1.intersection(words2)
    total_unique_words = words1.union(words2)
    
    similarity = (len(common_words) / len(total_unique_words)) * 100
    
    print("\n==========================================")
    print(f"🔍 Similarity Score : {similarity:.2f}%")
    print(f"📝 Common Words     : {', '.join(common_words) if common_words else 'None'}")
    
    if similarity > 60:
        print("⚠️  Result: High similarity detected (Possible Copy)!")
    else:
        print("✅ Result: Content looks mostly original.")
    print("==========================================")

if __name__ == "__main__":
    similarity_checker()
