from add_books import add_book
from issue_books import issue_book
from return_books import return_book
from show_books import show_books, search_book, remove_book
from utils import show_records

def main():
    while True:
        print("\n===== Library Menu =====")
        print("1. Add Book")
        print("2. Issue Book")
        print("3. Return Book")
        print("4. Show All Books")
        print("5. Search Book")
        print("6. Remove Book")
        print("7. Show Records")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            title = input("Enter book title: ")
            add_book(title)
        elif choice == "2":
            title = input("Enter book title to issue: ")
            student = input("Enter student name: ")
            days = int(input("Enter number of days issued: "))
            issue_book(title, student, days)
        elif choice == "3":
            title = input("Enter book title to return: ")
            days_used = int(input("Enter number of days used: "))
            return_book(title, days_used)
        elif choice == "4":
            show_books()
        elif choice == "5":
            title = input("Enter book title to search: ")
            search_book(title)
        elif choice == "6":
            title = input("Enter book title to remove: ")
            remove_book(title)
        elif choice == "7":
            show_records()
        elif choice == "8":
            print("Thank you for using the Library System!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
