# Personal Expense Tracker

# 1. Kharchulanni store cheyadaniki oka empty list
expenses = []

print("--- Welcome to Personal Expense Tracker ---")

# 2. Program aagakunda menu chupinchadaniki Infinite While Loop
while True:
    print("\nMENU:")
    print("1. Add Expense") 
    print("2. View All Expenses")
    print("3. View Total Spend")
    print("4. Exit")
    
    choice = input("\nEnter your choice (1-4): ")

    # 3. Add Expense Logic
    if choice == '1':
        item = input("Enter item name (e.g., Food, Petrol): ")
        try:
            amount = float(input("Enter amount: "))
            
            # Data ni Dictionary format lo save chesthunnam
            entry = {"item": item, "amount": amount}
            expenses.append(entry)
            print(f"Successfully added {item}!")
        except ValueError:
            print("Invalid input! Please enter a number for amount.")

    # 4. View All Expenses Logic
    elif choice == '2':
        if not expenses:
            print("\nNo expenses added yet.")
        else:
            print("\n--- Your Expenses ---")
            # List lo unna dictionaries ni loop chesthunnam
            for i, e in enumerate(expenses, 1):
                print(f"{i}. {e['item']}: {e['amount']} Rs")

    # 5. Total Spend Logic
    elif choice == '3':
        total = sum(e['amount'] for e in expenses)
        print(f"\nTotal Money Spent: {total} Rs")

    # 6. Exit Logic
    elif choice == '4':
        print("Exiting... Goodbye!")
        break

    else:
        print("Invalid choice! Please select between 1-4.")