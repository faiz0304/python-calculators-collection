# 02_advanced_ifelse_calculator.py
# Advanced Calculator using While Loop and If-Else
# This version allows multiple operations including modulus, floor division, and percentage.


# Helper function to handle division by zero
def helper():
    print(
        "\nInvalid Input! Zero Division Error\nNumbers can't be divided by zero (0)\n"
    )


# Infinite loop until user chooses to quit
while True:
    # Taking user inputs
    num1 = float(input("Enter First Number: "))
    num2 = float(input("Enter Second Number: "))

    # Display menu options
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
7. Percentage (num1 / num2 * 100)
: """
        )
    )

    # Exit condition
    if operation == 0:
        print("Good Bye\nExiting...")
        break

    # Perform operations
    elif operation == 1:
        print(f"Addition: {num1} + {num2} = {num1 + num2}")
    elif operation == 2:
        print(f"Subtraction: {num1} - {num2} = {num1 - num2}")
    elif operation == 3:
        print(f"Multiplication: {num1} * {num2} = {num1 * num2}")
    elif operation == 4:
        if num2 == 0:
            helper()
        else:
            print(f"Division: {num1} / {num2} = {num1 / num2}")
    elif operation == 5:
        if num2 == 0:
            helper()
        else:
            print(f"Quotient: {num1} // {num2} = {num1 // num2}")
    elif operation == 6:
        if num2 == 0:
            helper()
        else:
            print(f"Remainder: {num1} % {num2} = {num1 % num2}")
    elif operation == 7:
        if num2 == 0:
            helper()
        else:
            print(f"Percentage: {num1} / {num2} * 100 = {num1 / num2 * 100}%")
    else:
        print("Invalid Input! Please Enter Between 0 to 7")
