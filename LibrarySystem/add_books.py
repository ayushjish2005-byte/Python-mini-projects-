books = {}

def add_book(title):
    books[title] = {"status": "available", "student": None, "days": 0}
    print(f"Book '{title}' added successfully.")
