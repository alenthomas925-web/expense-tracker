expenses = []
#Runs the program in a loop until the user chooses to exit
while True:
    print("""\n========================
    EXPENSE TRACKER
=========================

1. Add Expense
2. View Expense
3. Total Spending
4. Delete Expense
5. Save & Exit\n
""")
    choice = input("Choose an option: ")
    if choice == "1":
        name = input("Enter expense name: ")
        amount = float(input("Enter expense amount: "))
        if amount != int(amount) or amount != float(amount):
            print("Please enter a valid amount (e.g., 10.00).")
            continue
        #Adds the expense to the list if it doesn't already exist
        else:
            expenses.append([name, amount])
            print(f"Expense '{name}' of amount ${amount:.2f} added successfully.\n")
    elif choice == "2":
        if not expenses:
            print("No expenses to show.")
        else:
            print("Expenses:")
            for expense in expenses:
                print(f"Name: {expense[0]}, Amount: ${expense[1]}")
    elif choice == "3":
        #Calculates the total spending by summing up the amounts of all expenses
        total = sum(float(expense[1]) for expense in expenses)
        print(f"Total spending: ${total:.2f}\n")
    elif choice == "4":
        if not expenses:
            print("No expenses to delete.\n")
        else:
            name = input("Enter the name of the expense to delete: ")
            #Deletes the expense with the given name from the list if it exists
            for expense in expenses:
                if expense[0] == name:
                    for i in range(len(expenses)):
                        if expenses[i][0] == name:
                            expenses.pop(i)
                    print(f"Expense '{name}' deleted successfully.\n")
    elif choice == "5":
        with open("expenses.txt", "w") as f:
            for expense in expenses:
                #Writes each expense to the file in a formatted manner
                f.write(f"Expense name: {expense[0]}, Amount: ${expense[1]:.2f}\n")
        print("Saving expenses and exiting...")
        exit()