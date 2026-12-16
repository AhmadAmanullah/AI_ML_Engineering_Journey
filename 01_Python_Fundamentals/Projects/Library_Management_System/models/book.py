class Book:  # class
    def __init__(
        self, book_id, book_title, book_price, book_author, is_available=True
    ):  # book add kernay kay liay yay function use ho raha hy
        self.book_id = book_id
        self.book_title = book_title
        self.book_price = book_price
        self.book_author = book_author
        self.is_available = is_available

    def update_book(self, book_id, book_title, book_price, book_author, is_available):
        self.book_id = book_id
        self.book_title = book_title
        self.book_price = book_price
        self.book_author = book_author
        self.is_available = is_available

    def display_info(self):
        print(
            self.book_id,
            "\n",
            self.book_title,
            "\n",
            self.book_price,
            "\n",
            self.book_author,
            "\n",
            self.is_available,
        )

    def borrow_book(self):
        if self.is_available is True:
            self.is_available = False
            print(f"{self.book_title} borrowed!")
        else:
            print(f"{self.book_title} is not available.")
