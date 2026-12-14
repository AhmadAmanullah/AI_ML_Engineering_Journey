# Realtime Calculator


def user_want_to_calculate():
    while True:
        local_user_input = (
            input("Do you want to make calculation: y/n?\n").lower().strip()
        )
        if local_user_input == "y" or local_user_input == "n":
            return local_user_input
        else:
            print("Invalid input! Please enter y or n.")


def main_calculate(first_value, second_value, operation):
    if operation == 1:
        return first_value + second_value
    elif operation == 2:
        return first_value - second_value
    elif operation == 3:
        return first_value * second_value
    elif operation == 4:
        try:
            return first_value / second_value
        except ZeroDivisionError:
            return "You divided number by zero"
    else:
        return "Invalid Operation"


user_want_cal = user_want_to_calculate()

while user_want_cal == "y":
    while True:
        first_value = input("Enter First Value:\n")
        try:
            converted_first_value = float(first_value)
            print("Your Entered FirstValue:\n", first_value)
            break
        except ValueError:
            print("Invalid input! Please enter a number.")

    while True:
        second_value = input("Enter Second Value:\n")
        try:
            converted_second_value = float(second_value)
            print("Your Entered SecondValue:\n", second_value)
            break
        except ValueError:
            print("Invalid input! Please enter a number.")

    print(
        "Select, What you want to main_calculate?\n",
        "Select 1 for Addition\n",
        "Select 2 for Subtraction\n",
        "Select 3 for Multiplication\n",
        "Select 4 for Division\n",
    )

    while True:
        user_opt = input("Enter what you want to calculate: \n")
        try:
            converted_user_input = int(user_opt)
            if converted_user_input in (1,2,3,4):
                print("Valid Input Operation Value")
                break
            else:
                print("Invalid Input Operation Value")
        except ValueError:
            print("Invalid input! Please enter a number.")

    print(
        f"Result: {main_calculate(converted_first_value, converted_second_value, converted_user_input)}"
    )
    user_want_cal = user_want_to_calculate()


if user_want_cal == "n":
    print("Calculation ended!\n")
