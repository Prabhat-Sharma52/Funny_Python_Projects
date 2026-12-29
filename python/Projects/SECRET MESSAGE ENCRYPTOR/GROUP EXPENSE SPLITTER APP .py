def expense_splitter():
    print("==========================================")
    print("       GROUP EXPENSE SPLITTER APP         ")
    print("==========================================")
    
    try:
        num_people = int(input("How many people are in the group? "))
        if num_people <= 0:
            print("Number of people must be greater than 0.")
            return
    except ValueError:
        print("Please enter a valid number.")
        return

    expenses = {}
    total_amount = 0

    for i in range(num_people):
        name = input(f"\nEnter name of person {i + 1}: ")
        try:
            paid = float(input(f"How much did {name} pay? ₹"))
        except ValueError:
            print("Invalid amount! Setting paid amount to 0.")
            paid = 0.0
            
        expenses[name] = paid
        total_amount += paid

    per_person_share = total_amount / num_people

    print("\n==========================================")
    print(f"💰 Total Group Expense : ₹{total_amount:.2f}")
    print(f"👤 Equal Share/Person  : ₹{per_person_share:.2f}")
    print("==========================================")

    for name, paid in expenses.items():
        balance = paid - per_person_share
        if balance > 0:
            print(f"✅ {name} gets back : ₹{balance:.2f}")
        elif balance < 0:
            print(f"❌ {name} needs to pay: ₹{abs(balance):.2f}")
        else:
            print(f"➖ {name} is completely settled.")

if __name__ == "__main__":
    expense_splitter()
