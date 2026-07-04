import math

while True:
    print("\n===== Python Calculator =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Square Root")
    print("7. Exit")
    print("8. View History")

    choice = input("Select an option: ")

    if choice == "7":
        print("Goodbye!")
        break

    if choice == "8":
        try:
            with open("history.txt", "r") as file:
                print("\n===== History =====")
                print(file.read())
        except FileNotFoundError:
            print("No history found.")
        continue

    if choice not in ["1", "2", "3", "4", "5", "6"]:
        print("Invalid option! Please try again.")
        continue

    if choice == "6":
        num = float(input("Enter a number: "))
    else:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

    if choice == "1":
        result = num1 + num2
        print("Result:", result)
        with open("history.txt", "a") as file:
            file.write(f"{num1} + {num2} = {result}\n")

    elif choice == "2":
        result = num1 - num2
        print("Result:", result)
        with open("history.txt", "a") as file:
            file.write(f"{num1} - {num2} = {result}\n")

    elif choice == "3":
        result = num1 * num2
        print("Result:", result)
        with open("history.txt", "a") as file:
            file.write(f"{num1} * {num2} = {result}\n")

    elif choice == "4":
        if num2 == 0:
            print("Error! Cannot divide by zero.")
        else:
            result = num1 / num2
            print("Result:", result)
            with open("history.txt", "a") as file:
                file.write(f"{num1} / {num2} = {result}\n")

    elif choice == "5":
        result = num1 ** num2
        print("Result:", result)
        with open("history.txt", "a") as file:
            file.write(f"{num1} ^ {num2} = {result}\n")

    elif choice == "6":
        if num < 0:
            print("Error! Cannot calculate square root of a negative number.")
        else:
            result = math.sqrt(num)
            print("Result:", result)
            with open("history.txt", "a") as file:
                file.write(f"√{num} = {result}\n")