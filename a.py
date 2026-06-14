"""
Simple interactive calculator.
Supports addition, subtraction, multiplication, division, power, and percent.
"""

import operator
import math

OPERATIONS = {
    "1": ("Add", operator.add),
    "2": ("Subtract", operator.sub),
    "3": ("Multiply", operator.mul),
    "4": ("Divide", operator.truediv),
    "5": ("Power", math.pow),
    "6": ("Percent", lambda x, y: x * y / 100),
}

SYMBOLS = {
    "1": "+",
    "2": "-",
    "3": "*",
    "4": "/",
    "5": "^",
    "6": "%",
}


def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")


def print_menu():
    print("\n=== Calculator ===")
    for key, (name, _) in OPERATIONS.items():
        print(f"{key}. {name}")
    print("0. Quit")


def main():
    while True:
        print_menu()
        choice = input("Choose an operation: ").strip()

        if choice == "0":
            print("Goodbye!")
            break

        if choice not in OPERATIONS:
            print("Invalid choice. Try again.")
            continue

        name, func = OPERATIONS[choice]
        x = get_number("Enter the first number: ")
        y = get_number("Enter the second number: ")

        try:
            result = func(x, y)
        except ZeroDivisionError:
            print("Error: Division by zero is not allowed.")
            continue

        symbol = SYMBOLS[choice]

        print(f"{name}: {x} {symbol} {y} = {result}")


if __name__ == '__main__':
    main()
