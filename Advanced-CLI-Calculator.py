def calculator(x, y):
    choice = input("Enter your choice (+, -, *, /, %, //, **, max, min): ")

    if choice == "+":
        print(x + y)

    elif choice == "-":
        print(x - y)

    elif choice == "*":
        print(x * y)

    elif choice == "/":
        if y == 0:
            print("Cannot divide by zero")
        else:
            print(x / y)

    elif choice == "%":
        print(x % y)

    elif choice == "//":
        if y == 0:
            print("Cannot divide by zero")
        else:
            print(x // y)

    elif choice == "**":
        print(x ** y)

    elif choice == "max":
        print(max(x, y))

    elif choice == "min":
        print(min(x, y))

    else:
        print("Invalid choice")


num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

calculator(num1, num2)