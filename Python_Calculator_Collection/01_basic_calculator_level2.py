# 01_basic_calculator.py
# Simple Calculator Program
# This program takes two numbers and performs basic arithmetic operations.

# Taking user inputs
num1 = float(input("Enter First Number: "))
num2 = float(input("Enter Second Number: "))

# Display operation choices
print("Choose Operation")
operation = int(
    input(
        """1. Addition
2. Subtract
3. Multiply
4. Division
: """
    )
)

# Performing operations using if-elif ladder
if operation == 1:
    result = num1 + num2
    print(f"Addition: {num1} + {num2} = {result}")
elif operation == 2:
    result = num1 - num2
    print(f"Subtraction: {num1} - {num2} = {result}")
elif operation == 3:
    result = num1 * num2
    print(f"Multiplication: {num1} * {num2} = {result}")
elif operation == 4:
    # Handling division by zero
    if num2 != 0:
        result = num1 / num2
        print(f"Division: {num1} / {num2} = {result}")
    else:
        print(
            "\nInvalid Input! Zero Division Error\nNumbers can't be divided by zero (0)"
        )
else:
    print("Invalid Input! Please Enter Between 1 to 4")
