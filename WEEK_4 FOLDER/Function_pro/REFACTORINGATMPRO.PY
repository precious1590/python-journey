def welcome():
    print("=====================================")
    print("      KAPPY  NATIONAL BANK  ")
    print("=====================================")
    print("Welcome to Kappy National Bank")
    print("1. Open Account")
    print("2. Login")
    print("3. Exit")  

    choice = input("Choose an option: ")

    return choice 


def open_account():
    username = input("Enter User name:")
    age = int(input("AGE:"))
    if age < 18:
        print("UNDERAGE")
    else:
        
        nationality = input("NATIONALITY:")
        create_password = input("Create your password:")
        verify_password = input("Verify Password:")

        if verify_password != create_password:
            print("NOT THE SAME PASSOWRD")
        else:
            initial_deposit = int(input("Enter deposit amount:"))

            if initial_deposit >= 5000:
                print("Account created successfully!")
                return username, age, nationality, create_password, initial_deposit
            else:
                print("Minimum opening balance is ₦5000.")
             
            
# username, age, nationality, password, initial_deposit = open_account()
def login(username,password):
    for login_counter in range(3):
        login_username = input("Enter username:")
        login_password = input("Enter password")
        if login_username == username and login_password == password:
            print("login sucessful!")
            break
        else:
            print("incorrect Credientials, try again")
    else:
        print("Account Locked.")
        print("Too many failed attempts.")
def main():
    choice = welcome()

    if choice == "1":
        account = open_account()

        if account is not None:
            username, age, nationality, password, initial_deposit = account

    elif choice == "2":
        print("You need to create an account first.")

    elif choice == "3":
        print("Thank you for banking with Kappy National Bank.")

    else:
        print("Invalid option.")
        
def show_menu():
    print("========= Kappy National Bank ==========")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Logout")
    print("========================================")

    main_choice = input("Choose an option: ")
    return main_choice