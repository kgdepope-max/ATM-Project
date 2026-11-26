#Simple ATM Menu#

balance = 1000000
correct_pin = "2813"

pin = input("Enter your pin: ")

if pin == correct_pin:
    print("Welcome back!")

    while True:
        print("ATM MENU: ")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            print("Available balance: R", balance)

        elif choice == "2":
            amount = float(input("Enter amount: R"))
            if amount > 0:
                balance = balance + amount
                print("Deposit successful!")
                print("New balance: R", balance)
            else:
                print("Enter a valid amount.")

        elif choice == "3":
            amount = float(input("Enter amount: R"))

            if amount <= 0:
                print("Enter a valid amount.")
            elif amount <= balance:
                balance = balance - amount
                print("Withdrawal successful!")
                print("New balance: R", balance)
            else:
                print("Insufficient funds.")

        elif choice == "4":
            print("Thank you for using our ATM. Goodbye!")
            break

        else:
            print("Invalid option. Choose 1 to 4.")

else:
    print("Incorrect pin, try again.")