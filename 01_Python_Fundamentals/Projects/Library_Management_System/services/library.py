from models.book import Book
from models.member import Member
from models.loan import Loan
import json
import datetime
from pathlib import Path


class Library:
    def __init__(self):
        self.books: list[Book] = []
        self.members: list[Member] = []
        self.loans: list[Loan] = []

    def add_book(self, book: Book):
        self.books.append(book)
        self.save_data()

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
        self.save_data()

    def delete_book(self, delete_id):
        book = self.search_book(delete_id)
        if book is None:
            print("book not found!")
            return
        else:
            print("book found!")
            for loan in self.loans:
                if loan.book.book_id == delete_id and not loan.is_returned:
                    print("Cannot delete. Book is currently borrowed.")
                    return

            self.loans = [
                loan for loan in self.loans
                if loan.book.book_id != delete_id
            ]

            self.books.remove(book)
            self.save_data()

            print("Book deleted successfully!")

    def add_member(self, member: Member):
        self.members.append(member)
        self.save_data()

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

    def update_member(self, update_member_id):
        member = self.search_member(update_member_id)
        if member is None:
            print("member not found!")
            return
        else:
            print("member found!")

        while True:
            new_member_name = input("Enter new member name: \n").strip()
            is_valid_new_member_name = new_member_name.replace(" ", "").isalpha()
            if is_valid_new_member_name == True:
                print("valid new member name")
                break
            else:
                print("invalid new member name")

        while True:
            new_member_contact = input("Enter new member contact:\n").strip()
            local_mobile_number = (
                new_member_contact.startswith("03")
                and len(new_member_contact) == 11
                and new_member_contact.isdigit()
            )
            international_mobile_number = (
                new_member_contact.startswith("+923")
                and len(new_member_contact) == 13
                and new_member_contact[1:].isdigit()
            )
            if local_mobile_number or international_mobile_number:
                print("valid mobile number!")
                break
            else:
                print("Invalid mobile number!")

        member.update_member(member.member_id, new_member_name, new_member_contact)
        self.save_data()

    def delete_member(self, delete_member_id):
        member = self.search_member(delete_member_id)

        if member is None:
            print("Member not found!")
            return

        else:
            print("Member found!")

            for loan in self.loans:
                if loan.member.member_id == delete_member_id:
                    print("Cannot delete member. Loan history exists.")
                    return

            self.members.remove(member)
            self.save_data()

            print("Member deleted successfully!")
            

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

    def borrow_book(self):
        while True:
            member_id = input("Enter member id: \n")
            try:
                member_id = int(member_id)
                if member_id <= 0:
                    print("Invalid member id")
                else:
                    print("Valid member id")
                    member = self.search_member(member_id)
                    if member is None:
                        print("Member not found!")
                        return
                    else:
                        print("Member found!")
                        break
            except ValueError:
                print("ValueError: please enter valid member id")

        while True:
            book_id = input("Enter book id: \n")
            try:
                book_id = int(book_id)
                if book_id <= 0:
                    print("Invalid book id")
                else:
                    print("Valid book id")
                    book = self.search_book(book_id)
                    if book is None:
                        print("Book not found!")
                        return
                    else:
                        print("Book found!")
                        if book.is_available:
                            print("Book is available.")
                            loan_id = len(self.loans) + 1
                            loan = Loan(loan_id, book, member, loan_duration=5)
                            self.add_loan(loan)
                            book.is_available = False
                            self.save_data()
                            print("Book borrow Successfully")
                        else:
                            print("Book is not available.")
                        break
            except ValueError:
                print("ValueError: please enter number only")

    def return_book(self):
        while True:
            loan_id = input("Enter loan id: \n")
            try:
                loan_id = int(loan_id)
                if loan_id <= 0:
                    print("Invalid loan id")
                else:
                    print("Valid loan id")
                    loan = self.search_loan(loan_id)
                    if loan is None:
                        print("Loan not found!")
                        return
                    else:
                        print("Loan found!")
                        if loan.is_returned:
                            print("loan already returned!")
                        else:
                            loan.return_book()
                            loan.book.is_available = True
                            self.save_data()
                            print("Book returned successfully!")
                        break
            except ValueError:
                print("ValueError: please enter number only")

    def view_report(self):
        available_books = 0
        borrowed_books = 0
        total_books = 0
        total_members = 0
        total_loans = 0
        active_loans = 0
        returned_loans = 0
        overdue_loans = 0

        for book in self.books:
            if book.is_available:
                available_books += 1
            else:
                borrowed_books += 1

        print(f"Available books = {available_books}")
        print(f"Borrowed books = {borrowed_books}")

        total_books = len(self.books)
        print(f"Total books = {total_books}")

        total_members = len(self.members)
        print(f"Total members = {total_members}")

        total_loans = len(self.loans)
        print(f"Total loans = {total_loans}")

        for loan in self.loans:
            if loan.is_returned:
                returned_loans += 1
            else:
                active_loans += 1
            if loan.is_overdue():
                overdue_loans += 1

        print(f"Total returned loans = {returned_loans}")
        print(f"Total active loans = {active_loans}")
        print(f"Total overdue loans = {overdue_loans}")

    def save_data(self):
        library = {"books": [], "members": [], "loans": []}

        for book in self.books:
            book_data = {
                "book_id": book.book_id,
                "book_title": book.book_title,
                "book_price": book.book_price,
                "book_author": book.book_author,
                "is_available": book.is_available,
            }
            library["books"].append(book_data)

        for member in self.members:
            member_data = {
                "member_id": member.member_id,
                "member_name": member.member_name,
                "member_contact": member.member_contact,
            }
            library["members"].append(member_data)

        for loan in self.loans:
            if loan.return_date is None:
                return_date = None
            else:
                return_date = loan.return_date.isoformat()
            loan_data = {
                "loan_id": loan.loan_id,
                "book_id": loan.book.book_id,
                "member_id": loan.member.member_id,
                "borrow_date": loan.borrow_date.isoformat(),
                "return_date": return_date,
                "is_returned": loan.is_returned,
                "loan_duration": loan.loan_duration,
            }
            library["loans"].append(loan_data)

        file_path = (
            Path(__file__).resolve().parent.parent / "data" / "library_data.json"
        )
        with open(file_path, "w") as file:
            json.dump(library, file, indent=4)

    def load_data(self):
        file_path = (
            Path(__file__).resolve().parent.parent / "data" / "library_data.json"
        )
        with open(file_path, "r") as file:
            library_data = json.load(file)

        for book_data in library_data["books"]:
            book = Book(
                book_data["book_id"],
                book_data["book_title"],
                book_data["book_price"],
                book_data["book_author"],
                book_data["is_available"],
            )
            self.books.append(book)
            
        for member_data in library_data["members"]:
            member = Member(
                member_data["member_id"],
                member_data["member_name"],
                member_data["member_contact"]
            )
            self.members.append(member)
            
        for loan_data in library_data["loans"]:
            book = self.search_book(loan_data["book_id"])
            member = self.search_member(loan_data["member_id"])

            borrow_date = datetime.date.fromisoformat(loan_data["borrow_date"])

            if loan_data["return_date"] is None:
                return_date = None
            else:
                return_date = datetime.date.fromisoformat(loan_data["return_date"])

            loan = Loan(
                loan_id=loan_data["loan_id"],
                book=book,
                member=member,
                borrow_date=borrow_date,
                return_date=return_date,
                is_returned=loan_data["is_returned"],
                loan_duration=loan_data["loan_duration"]
            )

            self.loans.append(loan)