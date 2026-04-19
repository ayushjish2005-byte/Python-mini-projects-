def record_transaction(entry):
    with open("records.txt", "a") as file:
        file.write(entry + "\n")

def read_transactions():
    try:
        with open("records.txt", "r") as file:
            for line in file:
                print(line.strip())
    except FileNotFoundError:
        print("No records yet.")

def show_records():
    print("\n===== Transaction Records =====")
    read_transactions()

def calculate_fine(days_used, allotted_days):
    if days_used <= allotted_days:
        return 0
    overdue = days_used - allotted_days
    fine = 0
    week = 1
    while overdue > 0:
        daily_rate = 10 * week
        for _ in range(7):
            if overdue > 0:
                fine += daily_rate
                overdue -= 1
        week += 1
    return fine
