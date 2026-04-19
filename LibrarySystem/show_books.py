import utils
from add_books import books

def show_books():
    print("\n===== Library Books =====")
    for title, info in books.items():
        print(f"{title} - {info['status']}")

def search_book(title):
    if title in books:
        print(f"Book '{title}' found - Status: {books[title]['status']}")
    else:
        print(f"Book '{title}' not found in library.")

def remove_book(title):
    if title in books:
        del books[title]
        utils.record_transaction(f"Removed '{title}' from library")
        print(f"Book '{title}' removed successfully.")
    else:
        print("Book not found.")
