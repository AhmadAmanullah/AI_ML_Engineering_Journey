class Loan:
    def __init__(
        self, loan_id, book, member, borrow_date, return_date=None, is_returned=False
    ):
        self.loan_id = loan_id
        self.book = book
        self.member = member
        self.borrow_date = borrow_date
        self.return_date = return_date
        self.is_returned = is_returned

    import datetime

    today = datetime.date.today()
    time = datetime.datetime.now()
    print(today)
    print(time)

    def return_book(self, return_date):
        if self.is_returned == True:
            print("book already returned!")
        else:
            self.return_date = return_date
            self.is_returned = True
