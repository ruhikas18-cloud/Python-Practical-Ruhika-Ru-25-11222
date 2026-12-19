from datetime import date


# Book Class
class Book:
    def __init__(self, isbn, title, author):
        if not Book.validate_isbn(isbn):
            raise ValueError("Invalid ISBN")

        self.isbn = isbn
        self.title = title
        self.author = author
        self.available = True

    @staticmethod
    def validate_isbn(isbn):
        return isbn.isdigit() and len(isbn) == 13


# Member Class
class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed_books = {}
        self.fine_balance = 0


# Library Class
class Library:
    DEFAULT_LOAN_DAYS = 14
    MAX_BOOKS = 3

    def __init__(self):
        self.books = {}
        self.members = {}
        self.transactions = []

    @classmethod
    def set_loan_days(cls, days):
        cls.DEFAULT_LOAN_DAYS = days

    def add_book(self, book):
        self.books[book.isbn] = book
        print("Book added successfully!")

    def add_member(self, member):
        self.members[member.member_id] = member
        print("Member added successfully!")

    def search_book(self, keyword):
        results = []

        for book in self.books.values():
            if (keyword.lower() in book.title.lower()
                    or keyword.lower() in book.author.lower()):
                results.append(book)

        return results

    def issue_book(self, member_id, isbn):
        if member_id not in self.members:
            print("Error: Member not found")
            return

        if isbn not in self.books:
            print("Error: Book not found")
            return

        member = self.members[member_id]
        book = self.books[isbn]

        if not book.available:
            print("Error: Book is unavailable")
            return

        if len(member.borrowed_books) >= self.MAX_BOOKS:
            print("Error: Borrowing limit reached")
            return

        due_date = date.today().toordinal() + self.DEFAULT_LOAN_DAYS

        member.borrowed_books[isbn] = due_date
        book.available = False

        self.transactions.append(
            f"Issued {book.title} to {member.name}"
        )

        print("Book issued successfully!")

    def return_book(self, member_id, isbn, return_days=0):
        if member_id not in self.members:
            print("Error: Member not found")
            return

        member = self.members[member_id]

        if isbn not in member.borrowed_books:
            print("Error: This book was not borrowed by member")
            return

        due_date = member.borrowed_books[isbn]
        returned_date = date.today().toordinal() + return_days

        late_days = max(0, returned_date - due_date)
        fine = late_days * 5

        member.fine_balance += fine

        del member.borrowed_books[isbn]
        self.books[isbn].available = True

        self.transactions.append(
            f"Returned {self.books[isbn].title} by {member.name}"
        )

        print("Book returned successfully!")
        print("Late Days:", late_days)
        print("Fine: Rs.", fine)

    def display_books(self):
        print("\n===== LIBRARY CATALOG =====")

        for book in self.books.values():
            status = "Available" if book.available else "Issued"

            print("Title:", book.title)
            print("Author:", book.author)
            print("ISBN:", book.isbn)
            print("Status:", status)
            print("-------------------")

    def show_transactions(self):
        print("\n===== TRANSACTION LOG =====")

        for transaction in self.transactions:
            print(transaction)


# Main Program
library = Library()

# Add books
library.add_book(Book("9780135166307", "Python Basics", "John Smith"))
library.add_book(Book("9780132350884", "Java Programming", "James Gosling"))
library.add_book(Book("9780131103627", "C Programming", "Dennis Ritchie"))

# Add members
library.add_member(Member("M101", "Ruhika"))
library.add_member(Member("M102", "Priya"))

while True:

    print("\n===== LIBRARY MANAGEMENT =====")
    print("1. Display Books")
    print("2. Search Book")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Show Transactions")
    print("6. Show Member Fine")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        library.display_books()

    elif choice == "2":
        keyword = input("Enter title or author: ")

        results = library.search_book(keyword)

        if results:
            for book in results:
                print(book.title, "-", book.author)
        else:
            print("No matching books found")

    elif choice == "3":
        member_id = input("Enter Member ID: ")
        isbn = input("Enter ISBN: ")
        library.issue_book(member_id, isbn)

    elif choice == "4":
        member_id = input("Enter Member ID: ")
        isbn = input("Enter ISBN: ")

        days = int(input("Enter days after today's date (0 if today): "))

        library.return_book(member_id, isbn, days)

    elif choice == "5":
        library.show_transactions()

    elif choice == "6":
        member_id = input("Enter Member ID: ")

        if member_id in library.members:
            print("Fine Balance: Rs.",
                  library.members[member_id].fine_balance)
        else:
            print("Member not found")

    elif choice == "7":
        print("Thank you for using Library Management System!")
        break

    else:
        print("Invalid choice")