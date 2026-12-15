# Library Management System


def library_menu():
    while True:
        print(
            "1. Add Book\n",
            "2. View Books\n",
            "3. Search Book\n",
            "4. Update Book\n",
            "5. Delete Book\n",
            "6. Register Member\n",
            "7. View Members\n",
            "8. Borrow Book\n",
            "9. Return Book\n",
            "10. View Reports\n",
            "11. Exit\n",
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


def process_the_user_choice(user_selected):
    if user_selected == 1:
        print("Go to book class and add book.")
    elif user_selected == 2:
        print("Go to book class and show book.")
    elif user_selected == 3:
        print("Go to book class and search book.")
    elif user_selected == 4:
        print("Go to book class and update book.")
    elif user_selected == 5:
        print("Go to book class and delete book.")
    elif user_selected == 6:
        print("Go to member class and register member.")
    elif user_selected == 7:
        print("Go to member class and view member.")
    elif user_selected == 8:
        print("Go to loan class and borrow book.")
    elif user_selected == 9:
        print("Go to loan class and return book.")
    elif user_selected == 10:
        print("Go to library class and view reports.")
    elif user_selected == 11:
        print("Quit application!")
        return False
    return True

MAGIC_NUMBERS = 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11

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
