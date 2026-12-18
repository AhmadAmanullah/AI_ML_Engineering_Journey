# Library Management System

from models.book import Book
from models.member import Member


def library_menu():
    while True:
        print(
            "1. Add Book\n",  # done
            "2. View Books\n",  # done
            "3. Search Book\n",  # done
            "4. Update Book\n",  # done
            "5. Delete Book\n",  # done
            "6. Register Member\n",  # done
            "7. View Members\n",  # done
            "8. Search Member\n",  # done
            "9. Update Member\n",  # done
            "10. Delete Member\n",  # done
            "11. Borrow Book\n",  # done
            "12. Return Book\n",
            "13. View Reports\n",
            "14. Exit\n",  # done
        )
        if get_the_user_choice() is False:
            return False


def get_the_user_choice():
    while True:
        user_selection = input("Welcome! Choose what you want to do?\n")
        try:
            converted_user_selection = int(user_selection)
            if converted_user_selection in (MAGIC_NUMBERS):
                print(f"You chose: {converted_user_selection}")
                return process_the_user_choice(converted_user_selection)
            else:
                print(
                    f"You entered {converted_user_selection}, so please enter value between given numbers."
                )
        except ValueError:
            print("ValueError! Please enter number.")


book1 = Book(1, "Python Basics", 100, "John", False)
book2 = Book(2, "Python Advance", 200, "Wick", True)
books = [book1, book2]

member1 = Member(1, "Ali", "03001234567")
member2 = Member(2, "Raza", "+923001234567")
members = [member1, member2]


def process_the_user_choice(user_selected):
    if user_selected == 1:
        while True:
            new_book_id = input("Enter new book ID: \n").lower().strip()
            try:
                converted_book_id = int(new_book_id)
                for a_book in books:
                    if a_book.book_id == converted_book_id:
                        print("Duplicate book id")
                        break
                else:
                    print("book id is unique")
                    break
            except ValueError:
                print("ValueError: Please enter number only")

        while True:
            new_book_title = input("Enter new book Title: \n").strip()
            is_valid_title = new_book_title.replace(" ", "").isalpha()
            if is_valid_title is True:
                print(f"You entered book title {new_book_title}")
                break
            else:
                print("Please enter string only")

        while True:
            new_book_price = input("Enter new book price: \n")
            try:
                new_book_price = int(new_book_price)
                if new_book_price < 0:
                    print("price is invalid")
                else:
                    print("price is valid")
                    break
            except ValueError:
                print("ValueError: Please enter number only")

        while True:
            new_book_author = input("Enter new book author name: \n").strip()
            is_valid_author = new_book_author.replace(" ", "").isalpha()
            if is_valid_author is True:
                print(f"You entered {new_book_author}")
                break
            else:
                print("Please enter string only")

        while True:
            is_book_available = (
                input("Enter new book availability:T/F \n").lower().strip()
            )
            if is_book_available == "t":
                new_book_available = True
                print(f"You entered {new_book_available}")
                break
            elif is_book_available == "f":
                new_book_available = False
                print(f"You entered {new_book_available}")
                break
            else:
                print("Please enter right value")

        new_book = Book(
            converted_book_id,
            new_book_title,
            new_book_price,
            new_book_author,
            new_book_available,
        )
        books.append(new_book)
    elif user_selected == 2:
        for book in books:
            book.display_info()
    elif user_selected == 3:
        while True:
            search_book_id = input("Enter book id that you want to search: \n")
            try:
                converted_search_book_id = int(search_book_id)
                for s_books in books:
                    if s_books.book_id == converted_search_book_id:
                        print("Book found!")
                        s_books.display_info()
                        break
                else:
                    print("Book not found!")
                break
            except ValueError:
                print("ValueError: Please enter number only")
    elif user_selected == 4:
        while True:
            update_book_id = input(
                "enter book id that you want to update: \n"
            )  # os book ki id jisay update kerna
            try:
                converted_update_book_id = int(update_book_id)
                for u_book in books:
                    if u_book.book_id == converted_update_book_id:
                        while True:  # is may new updated id lay rahay hain
                            new_updated_book_id = input("Enter new updated id: \n")
                            try:
                                converted_new_updated_book_id = int(new_updated_book_id)
                                for cu_book in books:
                                    if (
                                        cu_book is not u_book
                                        and cu_book.book_id
                                        == converted_new_updated_book_id
                                    ):
                                        print("Duplicated id found!")
                                        break
                                else:
                                    print("unique id found!")
                                    break
                            except ValueError:
                                print("ValueError: please enter number only")
                        while True:  # is may new updated name lay rahay hain
                            new_updated_book_Name = input(
                                "Enter new updated book name: \n"
                            ).strip()
                            is_valid_new_updated_book_name = (
                                new_updated_book_Name.replace(" ", "").isalpha()
                            )
                            if is_valid_new_updated_book_name == True:
                                print(f"You entered {new_updated_book_Name}")
                                break
                            else:
                                print("please enter valid string only")
                        while True:
                            new_updated_book_price = input(
                                "Enter new udpated price: \n"
                            )
                            try:
                                new_updated_book_price = int(new_updated_book_price)
                                if new_updated_book_price < 0:
                                    print("price is not valid (negative)")
                                else:
                                    print("price is valid")
                                    break
                            except ValueError:
                                print("ValueError: please enter number only")

                        while True:
                            new_updated_book_author = input(
                                "enter new updated book author name: \n"
                            ).strip()
                            is_valid_new_updated_book_author = (
                                new_updated_book_author.replace(" ", "").isalpha()
                            )
                            if is_valid_new_updated_book_author == True:
                                print(f"you entered {new_updated_book_author}")
                                break
                            else:
                                print("please enter string only")
                        while True:
                            is_new_updated_book_available = (
                                input("enter book availability: T/F \n").lower().strip()
                            )
                            if is_new_updated_book_available == "t":
                                new_updated_availability = True
                                break

                            elif is_new_updated_book_available == "f":
                                new_updated_availability = False
                                break
                            else:
                                print("please enter string correct string only")
                        u_book.update_book(
                            converted_new_updated_book_id,
                            new_updated_book_Name,
                            new_updated_book_price,
                            new_updated_book_author,
                            new_updated_availability,
                        )
                        break
                else:
                    print("id not found!")
                break
            except ValueError:
                print("ValueError: please enter number only")

    elif user_selected == 5:
        while True:
            del_book_id = input("Enter book id that you want to delete: \n")
            try:
                converted_del_book_id = int(del_book_id)
                for d_book in books:
                    if d_book.book_id == converted_del_book_id:
                        print("id found")
                        books.remove(d_book)
                        print("Book deleted successfully!")
                        break
                else:
                    print("book not found!")
                break
            except ValueError:
                print("ValueError: please enter number only")
    elif user_selected == 6:
        while True:
            new_member_id = input("Enter member id: \n")
            try:
                new_member_id = int(new_member_id)
                if new_member_id <= 0:
                    print("id is not valid")
                else:
                    for member in members:
                        if member.member_id == new_member_id:
                            print("duplicate member id")
                            break
                    else:
                        print("unique member id")
                        break
            except ValueError:
                print("ValueError: enter numbers only")

        while True:
            new_member_name = input("Enter memeber name: \n").strip()
            is_valid_member_name = new_member_name.replace(" ", "").isalpha()
            if is_valid_member_name == True:
                print(f"you entered {new_member_name}")
                break
            else:
                print("please enter valid string only")

        while True:
            new_member_contact = input("Enter member contact number:\n").strip()
            local_number = (
                new_member_contact.startswith("03")
                and len(new_member_contact) == 11
                and new_member_contact.isdigit()
            )
            international_number = (
                new_member_contact.startswith("+923")
                and len(new_member_contact) == 13
                and new_member_contact[
                    1:
                ].isdigit()  # used string slicing ta kay (+) jo (0) position pr hy chor ker baki digit check karo
            )
            if local_number or international_number:
                print(f"You entered member contact: {new_member_contact}")
                break
            else:
                print("Invalid contact! Enter a valid Pakistani number.")

        new_member = Member(new_member_id, new_member_name, new_member_contact)
        members.append(new_member)

    elif user_selected == 7:
        for member in members:
            member.display_info()
    elif user_selected == 8:
        print("search member here")
        while True:
            search_member_id = input("Enter serach member id: \n")
            try:
                search_member_id = int(search_member_id)
                for member in members:
                    if member.member_id == search_member_id:
                        member.display_info()
                        break
                else:
                    print("member not found!")
                break
            except ValueError:
                print("ValueError: please enter number only")
    elif user_selected == 9:
        while True:
            existing_member_id = input("Enter existing member id: \n")

            try:
                existing_member_id = int(existing_member_id)

                for ex_member in members:
                    if ex_member.member_id == existing_member_id:
                        ex_member.display_info()
                        print("Found member id")

                        while True:
                            new_member_id = input("Enter new member id: \n")

                            try:
                                new_member_id = int(new_member_id)

                                if new_member_id <= 0:
                                    print("ID is not valid")

                                else:
                                    for new_member in members:
                                        if (
                                            new_member is not ex_member
                                            and new_member.member_id == new_member_id
                                        ):
                                            print("Duplicate new member id")
                                            break

                                    else:
                                        print("Unique new member id")
                                        break

                            except ValueError:
                                print("ValueError: please enter number only")

                        break

                else:
                    print("Not found member id")
                    continue

                break

            except ValueError:
                print("ValueError: please enter number only")

        while True:
            new_member_name = input("Enter new member name: \n").strip()
            is_validate_new_member_name = new_member_name.replace(" ", "").isalpha()
            if is_validate_new_member_name == True:
                print(f"you entered {new_member_name}")
                break
            else:
                print("plesae enter valid name")

        while True:
            new_member_contact = input("Enter new member contact: \n").strip()
            is_local_number = (
                new_member_contact.startswith("03")
                and len(new_member_contact) == 11
                and new_member_contact.isdigit()
            )

            is_international_number = (
                new_member_contact.startswith("+923")
                and len(new_member_contact) == 13
                and new_member_contact[1:].isdigit()
            )
            if is_local_number or is_international_number:
                print(f"you entered new member contact {new_member_contact}")
                break
            else:
                print("please enter correct pakistani contact number")
        ex_member.update_member(new_member_id, new_member_name, new_member_contact)
    elif user_selected == 10:
        while True:
            delete_member_id = input("Enter delete member id: \n")
            try:
                delete_member_id = int(delete_member_id)
                if delete_member_id <= 0:
                    print("invalid id")
                else:
                    for member in members:
                        if member.member_id == delete_member_id:
                            print("member found!")
                            member.display_info()
                            while True:
                                delete_validation = (
                                    input("do you want to delete? (Y/y),(N,n)\n")
                                    .lower()
                                    .strip()
                                )
                                if delete_validation == "y":
                                    members.remove(member)
                                    print("member deleted!")
                                    break
                                elif delete_validation == "n":
                                    print("member not deleted!")
                                    break
                                else:
                                    print("please eneter string only")
                            break
                    else:
                        print("member not found!")
                    break
            except ValueError:
                print("ValuerError: please enter number only")

    elif user_selected == 11:
        while True:
            borrow_book_id = (
                input("Enter book id that you want to borrow: \n").lower().strip()
            )
            try:
                converted_borrow_book_id = int(borrow_book_id)
                break
            except ValueError:
                print("ValueError Please enter number only")

        for b_book in books:
            if b_book.book_id == converted_borrow_book_id:
                print("Book Found!")
                b_book.borrow_book()
                break
        else:
            print("Book not found")

    elif user_selected == 12:
        print("Go to loan class and return book.")
    elif user_selected == 13:
        print("Go to library class and view reports.")
    elif user_selected == 14:
        print("Quit application!")
        return False
    return True


MAGIC_NUMBERS = 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14

while True:
    is_user_entered = input("Do you want to visit library? Y/N \n").lower().strip()
    if is_user_entered == "y":
        print("User is in Library.\n")
        if library_menu() is False:
            break
    elif is_user_entered == "n":
        print("User doesn't want to visit library!")
        break
    else:
        print(f"You entered {is_user_entered} so chose right option.")
