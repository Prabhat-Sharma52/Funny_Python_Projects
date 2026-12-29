import math

def attendance_calculator():
    print("==========================================")
    print("    SMART ATTENDANCE & EXAM ELIGIBILITY   ")
    print("==========================================")
    
    try:
        total_classes = int(input("Enter total classes held so far: "))
        attended_classes = int(input("Enter number of classes you attended: "))
        
        if total_classes <= 0 or attended_classes < 0 or attended_classes > total_classes:
            print("Invalid numbers! Please check your input.")
            return
    except ValueError:
        print("Please enter whole numbers only!")
        return

    percentage = (attended_classes / total_classes) * 100
    print(f"\n📊 Current Attendance: {percentage:.2f}%")

    if percentage >= 75:
        # Calculate how many classes can be bunked safely
        can_bunk = math.floor((attended_classes - 0.75 * total_classes) / 0.75)
        print("🟢 Status: ELIGIBLE for exams!")
        print(f"😎 You can safely miss up to {can_bunk} upcoming classes.")
    else:
        # Calculate how many classes needed to reach 75%
        needed = math.ceil((0.75 * total_classes - attended_classes) / 0.25)
        print("🔴 Status: SHORT ATTENDANCE (Not Eligible)!")
        print(f"📚 You must attend the next {needed} classes continuously to reach 75%.")

if __name__ == "__main__":
    attendance_calculator()
