# 03_functions_calculator.py
# Advanced Calculator using Functions
# This version adds modular functions and a history feature.


# Helper function for zero division
def helper():
    print(
        "\nInvalid Input! Zero Division Error\nNumbers can't be divided by zero (0)\n"
    )


# Function Definitions for each operation
def add(num1, num2):
    result = num1 + num2
    history.append(result)
    print(f"Addition: {num1} + {num2} = {round(result, 2)}")


def sub(num1, num2):
    result = num1 - num2
    history.append(result)
    print(f"Subtraction: {num1} - {num2} = {round(result, 2)}")


def mul(num1, num2):
    result = num1 * num2
    history.append(result)
    print(f"Multiplication: {num1} * {num2} = {round(result, 2)}")


def div(num1, num2):
    if num2 == 0:
        helper()
    else:
        result = num1 / num2
        history.append(result)
        print(f"Division: {num1} / {num2} = {round(result, 2)}")


def floor_(num1, num2):
    if num2 == 0:
        helper()
    else:
        result = num1 // num2
        history.append(result)
        print(f"Quotient: {num1} // {num2} = {round(result, 2)}")


def modulo(num1, num2):
    if num2 == 0:
        helper()
    else:
        result = num1 % num2
        history.append(result)
        print(f"Remainder: {num1} % {num2} = {round(result, 2)}")


def percent(num1, num2):
    if num2 == 0:
        helper()
    else:
        result = num1 / num2 * 100
        history.append(result)
        print(f"Percentage: {num1} / {num2} * 100 = {round(result, 2)}%")


def show_history(history):
    if not history:
        print("History is empty.")
    else:
        print("\n---Calculation History---")
        for i, value in enumerate(history, start=1):
            print(f"{i}: {round(value, 2)}")


# Main Program Loop
history = []  # Stores calculation history
attempt = 0  # Keeps track of first attempt

while True:
    try:
        # Allow using last result
        if attempt != 0:
            num1 = input("Use Last Result? yes or no: ")
            if num1.lower() == "yes":
                num1 = history[-1]
            else:
                num1 = float(input("Enter First Number: "))
        else:
            num1 = float(input("Enter First Number: "))
            attempt = 1

        num2 = float(input("Enter Second Number: "))

        # Menu
        print("Choose Operation")
        operation = int(
            input(
                """0. Quit
1. Addition +
2. Subtract -
3. Multiply *
4. Division /
5. Quotient //
6. Remainder %
7. Percentage
8. Show History
: """
            )
        )

    except ValueError as v:
        print("Invalid Input!", v)
        continue

    # Exit condition
    if operation == 0:
        print("Good Bye\nExiting...")
        break

    # Perform operations
    elif operation == 1:
        add(num1, num2)
    elif operation == 2:
        sub(num1, num2)
    elif operation == 3:
        mul(num1, num2)
    elif operation == 4:
        div(num1, num2)
    elif operation == 5:
        floor_(num1, num2)
    elif operation == 6:
        modulo(num1, num2)
    elif operation == 7:
        percent(num1, num2)
    elif operation == 8:
        show_history(history)
    else:
        print("Invalid Input! Please Enter Between 0 to 8")
