print("Welcome to Python Calculator!")
# Python Calculator
# A simple calculator with basic arithmetic operations.

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return None
    return a / b


def get_number(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Invalid input! Please enter a valid number.")


def calculator():
    print("\n========== PYTHON CALCULATOR ==========")

    while True:
        print("\nChoose an operation:")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        print("5. Exit")

        choice = input("\nEnter your choice (1-5): ")

        if choice == "5":
            print("\nThank you for using the calculator!")
            break

        if choice not in ["1", "2", "3", "4"]:
            print("Invalid choice! Please select between 1 and 5.")
            continue

        num1 = get_number("Enter first number: ")
        num2 = get_number("Enter second number: ")

        if choice == "1":
            result = add(num1, num2)
            symbol = "+"

        elif choice == "2":
            result = subtract(num1, num2)
            symbol = "-"

        elif choice == "3":
            result = multiply(num1, num2)
            symbol = "*"

        elif choice == "4":
            result = divide(num1, num2)
            symbol = "/"

            if result is None:
                print("Error: Division by zero is not allowed!")
                continue

        print(f"\nResult: {num1:g} {symbol} {num2:g} = {result:g}")


if __name__ == "__main__":
    calculator()
