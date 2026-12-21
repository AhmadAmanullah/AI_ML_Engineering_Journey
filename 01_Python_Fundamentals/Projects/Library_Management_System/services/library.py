from models.book import Book
from models.member import Member
from models.loan import Loan
import datetime


class Library:
    def __init__(self):
        self.books: list[Book] = []
        self.members: list[Member] = []
        self.loans: list[Loan] = []

    def add_book(self, book: Book):
        self.books.append(book)

    def view_books(self):
        if not self.books:
            print("No books available.")
        else:
            for book in self.books:
                book.display_info()

    def search_book(self, book_id: int):
        for book in self.books:
            if book.book_id == book_id:
                return book
        else:
            return None

    def update_book(self, book_id: int):
        to_update_book = self.search_book(book_id)
        if to_update_book is None:
            print("book not found!")
            return
        while True:
            new_book_title = input("Enter new book title: \n").strip()
            is_valid_book_title = new_book_title.replace(" ", "").isalpha()
            if is_valid_book_title == True:
                print("Valid book title!")
                break
            else:
                print("Enter valid book title!")

        while True:
            new_book_price = input("Enter new book price: \n")
            try:
                new_book_price = int(new_book_price)
                if new_book_price <= 0:
                    print("invalid book price")
                else:
                    print("valid book price")
                    break
            except ValueError:
                print("ValueError:please enter number only")

        while True:
            new_book_author = input("Enter new book author:\n").strip()
            is_valid_book_author = new_book_author.replace(" ", "").isalpha()
            if is_valid_book_author == True:
                print("Valid book author!")
                break
            else:
                print("Enter valid book author!")

        to_update_book.update_book(
            to_update_book.book_id,
            new_book_title,
            new_book_price,
            new_book_author,
            to_update_book.is_available,
        )

    def add_member(self, member: Member):
        self.members.append(member)

    def view_members(self):
        if not self.members:
            print("No members available.")
        else:
            for member in self.members:
                member.display_info()

    def search_member(self, member_id):
        for member in self.members:
            if member.member_id == member_id:
                return member
        else:
            return None

    def add_loan(self, loan: Loan):
        self.loans.append(loan)

    def view_loans(self):
        if not self.loans:
            print("No loan available.")
        else:
            for loan in self.loans:
                loan.display_info()

    def search_loan(self, loan_id):
        for loan in self.loans:
            if loan.loan_id == loan_id:
                return loan
        else:
            return None


library = Library()
lib_book_0 = Book(10, "English", 1500, "Ali", True)
library.add_book(lib_book_0)
# library.view_books()

lib_member_0 = Member(10, "Ben", "03123456789")
library.add_member(lib_member_0)
# library.view_members()

lib_loan_0 = Loan(
    10,
    lib_book_0,
    lib_member_0,
    borrow_date=datetime.date.today(),
    is_returned=False,
    loan_duration=5,
)
library.add_loan(lib_loan_0)
# library.view_loans()

# result = library.search_book(10)
# print(result)
# result = library.search_member(10)
# print(result)
# result = library.search_loan(10)
# print(result)

# library.view_books()
# library.update_member(10)

library.update_book(10)
library.view_books()