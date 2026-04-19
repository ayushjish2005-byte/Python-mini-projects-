import utils
from add_books import books

def issue_book(title, student, days):
    if title in books and books[title]["status"] == "available":
        books[title] = {"status": "issued", "student": student, "days": days}
        utils.record_transaction(f"Issued '{title}' to {student} for {days} days")
        print(f"Book '{title}' issued to {student}.")
    else:
        print("Book not available.")
