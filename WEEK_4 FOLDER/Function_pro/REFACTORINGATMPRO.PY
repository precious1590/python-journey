def welcome():
    print("=====================================")
    print("       KAPPY NATIONAL BANK")
    print("=====================================")
    print("Welcome to Kappy National Bank")
    print("1. Open Account")
    print("2. Login")
    print("3. Exit")

    choice = input("Choose an option: ")
    return choice


def open_account():
    username = input("Enter username: ")
    age = int(input("Enter age: "))

    if age < 18:
        print("UNDERAGE")
        return None

    nationality = input("Enter nationality: ")

    create_password = input("Create your password: ")
    verify_password = input("Verify password: ")

    if verify_password != create_password:
        print("PASSWORDS DO NOT MATCH")
        return None

    initial_deposit = int(input("Enter deposit amount: "))

    if initial_deposit < 5000:
        print("Minimum opening balance is ₦5000.")
        return None

    print("Account created successfully!")

    return username, age, nationality, create_password, initial_deposit


def login(username, password):
    for login_counter in range(3):
        login_username = input("Enter username: ")
        login_password = input("Enter password: ")

        if login_username == username and login_password == password:
            print("Login successful!")
            return True
        else:
            print("Incorrect credentials, try again.")

    print("Account Locked.")
    print("Too many failed attempts.")
    return False


def show_menu():
    print("========= Kappy National Bank ==========")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Logout")
    print("========================================")

    main_choice = input("Choose an option: ")
    return main_choice


def check_balance(balance):
    print("Your current balance is ₦", balance)


def deposit(balance):
    deposit_amount = int(input("How much would you like to deposit? "))

    balance = balance + deposit_amount

    print("Deposit successful.")
    print("Your new balance is ₦", balance)

    return balance


def withdraw(balance):
    withdrawal_amount = int(input("How much would you like to withdraw? "))

    if withdrawal_amount > balance:
        print("Insufficient funds.")
        return balance

    balance = balance - withdrawal_amount

    print("Withdrawal successful.")
    print("Your new balance is ₦", balance)

    return balance


def main():
    choice = welcome()

    if choice == "1":
        account = open_account()

        if account is not None:
            username, age, nationality, password, balance = account

            logged_in = login(username, password)

            if logged_in:
                while True:
                    main_choice = show_menu()

                    if main_choice == "1":
                        check_balance(balance)

                    elif main_choice == "2":
                        balance = deposit(balance)

                    elif main_choice == "3":
                        balance = withdraw(balance)

                    elif main_choice == "4":
                        print("Thank you for banking with Kappy National Bank.")
                        break

                    else:
                        print("Invalid option.")

    elif choice == "2":
        print("You need to create an account first.")

    elif choice == "3":
        print("Thank you for banking with Kappy National Bank.")

    else:
        print("Invalid option.")


main()