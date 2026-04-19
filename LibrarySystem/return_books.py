import utils
from add_books import books

def return_book(title, days_used):
    if title in books and books[title]["status"] == "issued":
        student = books[title]["student"]
        allotted_days = books[title]["days"]
        fine = utils.calculate_fine(days_used, allotted_days)
        books[title] = {"status": "available", "student": None, "days": 0}
        utils.record_transaction(f"Returned '{title}' by {student}, Fine: ₹{fine}")
        print(f"Book '{title}' returned. Fine: ₹{fine}")
    else:
        print("Book not issued or not found.")
