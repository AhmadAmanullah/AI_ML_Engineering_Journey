import datetime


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
        self.book = book
        self.member = member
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


loan_auto_0 = Loan(1, "Python Basic", "Ahmad")
loan_auto_0.return_book()

print(
    f"Book borrow date is: {loan_auto_0.borrow_date} and return date is {loan_auto_0.return_date} and due date is {loan_auto_0.due_date} "
)
