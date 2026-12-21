import datetime
from models.book import Book
from models.member import Member


class Loan:
    def __init__(
        self,
        loan_id,
        book,
        member,
        borrow_date=None,
        return_date=None,
        is_returned=False,
        loan_duration=2,
    ):
        self.loan_id = loan_id
        self.book: Book = book
        self.member: Member = member
        if borrow_date is None:
            borrow_date = datetime.date.today()
        self.borrow_date = borrow_date
        self.return_date = return_date
        self.is_returned = is_returned
        self.loan_duration = loan_duration
        due_date = borrow_date + datetime.timedelta(days=loan_duration)
        self.due_date = due_date

    def return_book(self, return_date=None):
        if self.is_returned:
            print("book already returned!")
        else:
            if return_date is None:
                return_date = datetime.date.today()
            self.return_date = return_date
            self.is_returned = True

    def is_overdue(self):
        if self.is_returned:
            return False
        return datetime.date.today() > self.due_date

    def get_late_days(self):
        if self.is_returned:
            returned_late_days = (self.return_date - self.due_date).days
            return max(0, returned_late_days)
        else:
            not_return_late_days = (datetime.date.today() - self.due_date).days
            return max(0, not_return_late_days)

    def display_info(self):
        print(
            self.book.book_title,
            "\n",
            self.member.member_name,
            "\n",
            self.borrow_date,
            "\n",
            self.due_date,
            "\n",
            self.return_date,
            "\n",
            self.is_returned,
            "\n",
            self.loan_duration,
            "\n",
            self.is_overdue(),
            "\n",
            self.get_late_days(),
        )


# loan_auto_0 = Loan(1, "Python Basic", "Ahmad")
# loan_auto_0.return_book(datetime.date(2026, 12, 18))
# print(loan_auto_0.get_late_days())

# loan2 = Loan(
#     2, "Python Advanced", "Ali",
#     borrow_date=datetime.date(2026, 12, 15),
#     loan_duration=2
# )
# loan2.return_book(datetime.date(2026, 12, 20))
# print(loan2.get_late_days())

# loan3 = Loan(
#     3, "Python Pro", "Raza",
#     borrow_date=datetime.date(2026, 12, 15),
#     loan_duration=2
# )
# print(loan3.get_late_days())

# loan4 = Loan(
#     4, "Python Master", "Usman",
#     borrow_date=datetime.date(2026, 12, 15),
#     loan_duration=5
# )
# loan4.return_book(datetime.date(2026, 12, 20))
# print(loan4.get_late_days())
