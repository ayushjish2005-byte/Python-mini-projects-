from atm_operations import display_balance, withdraw_money, deposit_money, show_statement

def main():
    while True:
        print("\n===== ATM Menu =====")
        print("1. Display Balance")
        print("2. Withdraw Money")
        print("3. Deposit Money")
        print("4. Statement")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            display_balance()
        elif choice == "2":
            amount = float(input("Enter amount to withdraw: "))
            withdraw_money(amount)
        elif choice == "3":
            amount = float(input("Enter amount to deposit: "))
            deposit_money(amount)
        elif choice == "4":
            show_statement()
        elif choice == "5":
            print("Thank you for using the ATM!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
