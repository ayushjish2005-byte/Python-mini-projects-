def record_transaction(entry):
    with open("transactions.txt", "a") as file:
        file.write(entry + "\n")

def read_transactions():
    try:
        with open("transactions.txt", "r") as file:
            for line in file:
                print(line.strip())
    except FileNotFoundError:
        print("No transactions yet.")
