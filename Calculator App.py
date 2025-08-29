def show_menu():
    print("1. Addition(+)")
    print("2. Subtraction(-)")
    print("3. Multiplication(*)")
    print("4. Division(/)")
    print("5. Power(a^b)")
    print("6. Modulus(//)")
    print("7. Exit.")

def calculator():
    print("Welcome To Divine's Calculator App")
    while True:
        show_menu()
        choice = input("Enter options between 1-7: ")
        if choice == 7:
            print("Thanks for using, goodbye")
            break
        if choice in ("1", "2", "3", "4", "5", "6"):
            try:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))

                if choice == "1":
                    result = num1 + num2
                    op = "+"

                elif choice == "2":
                    result = num1 - num2
                    op = "-"

                elif choice == "3":
                    result = num1 * num2
                    op = "*"

                elif choice == "4":
                    if num2 != 0:
                        result = num1 / num2
                        op = "/"

                elif choice == "5":
                    result = num1 ^ num2
                    op = "^"

                elif choice == "6":
                    result = num1 % num2
                    op = "%"

                print(f"Result: {num1} {op} {num2} = {result}")
            except ValueError:
                print("Invalid input! please enter a valid number")
    else:
        print("Please input a valid option")
calculator()




