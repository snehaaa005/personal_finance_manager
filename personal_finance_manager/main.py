from src.menu import *

def main():
    while True:
        print("\nPERSONAL FINANCE MANAGER")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Reports")
        print("4. Show Chart")
        print("5. Backup Data")
        print("6. Restore Data")
        print("7. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            show_reports()
        elif choice == "4":
            show_chart()
        elif choice == "5":
            backup_data()
        elif choice == "6":
            restore_data()
        elif choice == "7":
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()
