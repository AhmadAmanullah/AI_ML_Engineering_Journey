
# Library Management System

from services.library import Library
from models.book import Book
from models.member import Member

library = Library()
library.load_data()

MAGIC_NUMBERS = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14)


def library_menu():
    while True:
        print(
            "\n1. Add Book",
            "\n2. View Books",
            "\n3. Search Book",
            "\n4. Update Book",
            "\n5. Delete Book",
            "\n6. Register Member",
            "\n7. View Members",
            "\n8. Search Member",
            "\n9. Update Member",
            "\n10. Delete Member",
            "\n11. Borrow Book",
            "\n12. Return Book",
            "\n13. View Reports",
            "\n14. Exit",
        )

        if get_the_user_choice() is False:
            return False


def get_the_user_choice():
    while True:
        user_selection = input("\nWelcome! Choose what you want to do:\n")

        try:
            converted_selection = int(user_selection)

            if converted_selection in MAGIC_NUMBERS:
                print(f"You chose: {converted_selection}")
                return process_the_user_choice(converted_selection)
            else:
                print("Please choose a number between 1 and 14.")

        except ValueError:
            print("Please enter numbers only.")


def process_the_user_choice(user_selected):

    # 1. Add Book
    if user_selected == 1:

        while True:
            new_book_id = input("Enter new book ID:\n").strip()

            try:
                converted_book_id = int(new_book_id)

                if converted_book_id <= 0:
                    print("Invalid book ID.")
                    continue

                existing_book = library.search_book(converted_book_id)

                if existing_book is not None:
                    print("Duplicate book ID.")
                else:
                    print("Book ID is unique.")
                    break

            except ValueError:
                print("Please enter numbers only.")

        while True:
            new_book_title = input("Enter new book title:\n").strip()

            if new_book_title.replace(" ", "").isalpha():
                break
            else:
                print("Please enter a valid book title.")

        while True:
            new_book_price = input("Enter new book price:\n")

            try:
                new_book_price = int(new_book_price)

                if new_book_price < 0:
                    print("Price cannot be negative.")
                else:
                    break

            except ValueError:
                print("Please enter numbers only.")

        while True:
            new_book_author = input("Enter new book author:\n").strip()

            if new_book_author.replace(" ", "").isalpha():
                break
            else:
                print("Please enter a valid author name.")

        while True:
            availability = input("Is book available? (T/F):\n").lower().strip()

            if availability == "t":
                new_book_available = True
                break
            elif availability == "f":
                new_book_available = False
                break
            else:
                print("Please enter T or F.")

        new_book = Book(
            converted_book_id,
            new_book_title,
            new_book_price,
            new_book_author,
            new_book_available,
        )

        library.add_book(new_book)
        print("Book added successfully!")

    # 2. View Books
    elif user_selected == 2:
        library.view_books()

    # 3. Search Book
    elif user_selected == 3:

        while True:
            search_book_id = input("Enter book ID to search:\n")

            try:
                converted_search_book_id = int(search_book_id)

                if converted_search_book_id <= 0:
                    print("Invalid book ID.")
                    continue

                book = library.search_book(converted_search_book_id)

                if book is not None:
                    print("Book found!")
                    book.display_info()
                else:
                    print("Book not found.")

                break

            except ValueError:
                print("Please enter numbers only.")

    # 4. Update Book
    elif user_selected == 4:

        while True:
            update_book_id = input("Enter existing book ID:\n")

            try:
                converted_update_book_id = int(update_book_id)

                if converted_update_book_id <= 0:
                    print("Invalid book ID.")
                    continue

                library.update_book(converted_update_book_id)
                break

            except ValueError:
                print("Please enter numbers only.")

    # 5. Delete Book
    elif user_selected == 5:

        while True:
            delete_book_id = input("Enter book ID to delete:\n")

            try:
                converted_delete_book_id = int(delete_book_id)

                if converted_delete_book_id <= 0:
                    print("Invalid book ID.")
                    continue

                library.delete_book(converted_delete_book_id)
                break

            except ValueError:
                print("Please enter numbers only.")

    # 6. Register Member
    elif user_selected == 6:

        while True:
            new_member_id = input("Enter new member ID:\n")

            try:
                new_member_id = int(new_member_id)

                if new_member_id <= 0:
                    print("Invalid member ID.")
                    continue

                existing_member = library.search_member(new_member_id)

                if existing_member is not None:
                    print("Duplicate member ID.")
                else:
                    break

            except ValueError:
                print("Please enter numbers only.")

        while True:
            new_member_name = input("Enter member name:\n").strip()

            if new_member_name.replace(" ", "").isalpha():
                break
            else:
                print("Please enter a valid name.")

        while True:
            new_member_contact = input("Enter member contact:\n").strip()

            local_number = (
                new_member_contact.startswith("03")
                and len(new_member_contact) == 11
                and new_member_contact.isdigit()
            )

            international_number = (
                new_member_contact.startswith("+923")
                and len(new_member_contact) == 13
                and new_member_contact[1:].isdigit()
            )

            if local_number or international_number:
                break
            else:
                print("Please enter a valid Pakistani contact number.")

        new_member = Member(
            new_member_id,
            new_member_name,
            new_member_contact,
        )

        library.add_member(new_member)
        print("Member registered successfully!")

    # 7. View Members
    elif user_selected == 7:
        library.view_members()

    # 8. Search Member
    elif user_selected == 8:

        while True:
            search_member_id = input("Enter member ID to search:\n")

            try:
                search_member_id = int(search_member_id)

                if search_member_id <= 0:
                    print("Invalid member ID.")
                    continue

                member = library.search_member(search_member_id)

                if member is not None:
                    print("Member found!")
                    member.display_info()
                else:
                    print("Member not found.")

                break

            except ValueError:
                print("Please enter numbers only.")

    # 9. Update Member
    elif user_selected == 9:

        while True:
            update_member_id = input("Enter existing member ID:\n")

            try:
                update_member_id = int(update_member_id)

                if update_member_id <= 0:
                    print("Invalid member ID.")
                    continue

                library.update_member(update_member_id)
                break

            except ValueError:
                print("Please enter numbers only.")

    # 10. Delete Member
    elif user_selected == 10:

        while True:
            delete_member_id = input("Enter member ID to delete:\n")

            try:
                delete_member_id = int(delete_member_id)

                if delete_member_id <= 0:
                    print("Invalid member ID.")
                    continue

                member = library.search_member(delete_member_id)

                if member is None:
                    print("Member not found.")
                    break

                member.display_info()

                while True:
                    confirmation = input(
                        "Do you want to delete this member? (Y/N):\n"
                    ).lower().strip()

                    if confirmation == "y":
                        library.delete_member(delete_member_id)
                        break
                    elif confirmation == "n":
                        print("Member not deleted.")
                        break
                    else:
                        print("Please enter Y or N.")

                break

            except ValueError:
                print("Please enter numbers only.")

    # 11. Borrow Book
    elif user_selected == 11:
        library.borrow_book()
        

    # 12. Return Book
    elif user_selected == 12:
        library.return_book()

    # 13. View Reports
    elif user_selected == 13:
        library.view_report()

    # 14. Exit
    elif user_selected == 14:
        print("Quit application!")
        return False

    return True


# Application entry point
while True:
    user_decision = input(
        "\nDo you want to visit the library? (Y/N):\n"
    ).lower().strip()

    if user_decision == "y":
        print("Welcome to the Library!\n")

        if library_menu() is False:
            break

    elif user_decision == "n":
        print("You don't want to visit the library.")
        break

    else:
        print("Please enter Y or N.")
