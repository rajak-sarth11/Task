# Book Class
class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.is_issued = False

    def __str__(self):
        status = "Issued" if self.is_issued else "Available"
        return f"[{self.book_id}] {self.title} by {self.author} ({status})"


# Member Class
class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.issued_books = []

    def __str__(self):
        return f"[{self.member_id}] {self.name}"


# Library Class
class Library:
    def __init__(self):
        self.books = []
        self.members = []

    # Add Book
    def add_book(self, book):
        self.books.append(book)
        print("Book added successfully.")

    # Add Member
    def add_member(self, member):
        self.members.append(member)
        print("Member registered successfully.")

    # Show Available Books
    def show_books(self):
        print("\nAvailable Books:")
        for book in self.books:
            print(book)

    # Issue Book
    def issue_book(self, book_id, member_id):
        book = self.find_book(book_id)
        member = self.find_member(member_id)

        if book and member:
            if not book.is_issued:
                book.is_issued = True
                member.issued_books.append(book)
                print("Book issued successfully.")
            else:
                print("Book already issued.")
        else:
            print("Book or Member not found.")

    # Return Book
    def return_book(self, book_id, member_id):
        member = self.find_member(member_id)

        if member:
            for book in member.issued_books:
                if book.book_id == book_id:
                    book.is_issued = False
                    member.issued_books.remove(book)
                    print("Book returned successfully.")
                    return
            print("This member has not issued this book.")
        else:
            print("Member not found.")

    # Find Book
    def find_book(self, book_id):
        for book in self.books:
            if book.book_id == book_id:
                return book
        return None

    # Find Member
    def find_member(self, member_id):
        for member in self.members:
            if member.member_id == member_id:
                return member
        return None


# Create Library
library = Library()

# Add Books
library.add_book(Book(1, "Python Basics", "Guido"))
library.add_book(Book(2, "OOP in Python", "James"))
library.add_book(Book(3, "Data Structures", "Mark"))

# Add Members
library.add_member(Member(101, "Sarth"))
library.add_member(Member(102, "Ankit"))

# Show Books
library.show_books()

# Issue Book
library.issue_book(1, 101)

# Show Books After Issue
library.show_books()

# Return Book
library.return_book(1, 101)

# Show Books After Return
library.show_books()