# 04_dict_functions_calculator.py
# Advanced Calculator using Functions + Dictionary Mapping
# This version uses dictionary for cleaner code and function mapping.


# Helper function for zero division
def helper():
    print(
        "\nInvalid Input! Zero Division Error\nNumbers can't be divided by zero (0)\n"
    )


# Operation Functions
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


# Main Program
history = []
attempt = 0

# Dictionary to map operations with functions
operations = {
    1: add,
    2: sub,
    3: mul,
    4: div,
    5: floor_,
    6: modulo,
    7: percent,
}

while True:
    try:
        # Use last result option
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

        # Menu Options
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
    # Call function dynamically from dictionary
    elif operation in operations:
        operations[operation](num1, num2)
    # Show history option
    elif operation == 8:
        show_history(history)
    else:
        print("Invalid Input! Please Enter Between 0 to 8")
