import utils

balance = 10000.0  # Initial balance

def display_balance():
    print(f"Your current balance is: ₹{balance}")

def withdraw_money(amount):
    global balance
    if amount <= balance:
        balance -= amount
        utils.record_transaction(f"Withdraw: ₹{amount}")
        print("Withdrawal successful.")
    else:
        print("Insufficient balance.")

def deposit_money(amount):
    global balance
    balance += amount
    utils.record_transaction(f"Deposit: ₹{amount}")
    print("Deposit successful.")

def show_statement():
    print("\n===== Transaction Statement =====")
    utils.read_transactions()
