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

    def add_member(self, member: Member):
        self.members.append(member)

    def view_members(self):
        if not self.members:
            print("No members available.")
        else:
            for member in self.members:
                member.display_info()

    def add_loan(self, loan: Loan):
        self.loans.append(loan)

    def viwe_loans(self):
        if not self.loans:
            print("No loan available.")
        else:
            for loan in self.loans:
                loan.display_info()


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
library.viwe_loans()
