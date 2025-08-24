# Simple Calculator Program

def calculator():
    print("Simple Calculator")
    print("Operations: +, -, *, /")

    # Taking user input
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    op = input("Enter operation (+, -, *, /): ")

    # Performing calculation
    if op == "+":
        result = num1 + num2
    elif op == "-":
        result = num1 - num2
    elif op == "*":
        result = num1 * num2
    elif op == "/":
        if num2 != 0:
            result = num1 / num2
        else:
            result = "Error! Division by zero."
    else:
        result = "Invalid Operation!"

    print("Result:", result)

# Run program
calculator()
