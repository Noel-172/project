#!/usr/bin/env python3
"""
Simple Calculator Application
Supports basic arithmetic operations: +, -, *, /
"""

def add(x, y):
    """Add two numbers"""
    return x + y


def subtract(x, y):
    """Subtract two numbers"""
    return x - y


def multiply(x, y):
    """Multiply two numbers"""
    return x * y


def divide(x, y):
    """Divide two numbers"""
    if y == 0:
        return "Error: Cannot divide by zero"
    return x / y


def calculator():
    """Main calculator function"""
    print("=" * 40)
    print("       SIMPLE CALCULATOR")
    print("=" * 40)
    print("\nOperations:")
    print("  + : Addition")
    print("  - : Subtraction")
    print("  * : Multiplication")
    print("  / : Division")
    print("  q : Quit")
    print("-" * 40)
    
    while True:
        try:
            # Get input from user
            print("\nEnter operation (+, -, *, /) or 'q' to quit:")
            operation = input("Operation: ").strip().lower()
            
            # Check for quit
            if operation == 'q':
                print("\nThank you for using the calculator!")
                break
            
            # Validate operation
            if operation not in ['+', '-', '*', '/']:
                print("Invalid operation. Please enter +, -, *, / or q")
                continue
            
            # Get numbers
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            
            # Perform calculation
            if operation == '+':
                result = add(num1, num2)
            elif operation == '-':
                result = subtract(num1, num2)
            elif operation == '*':
                result = multiply(num1, num2)
            elif operation == '/':
                result = divide(num1, num2)
            
            # Display result
            print(f"\n{num1} {operation} {num2} = {result}")
            
        except ValueError:
            print("Error: Please enter valid numbers")
        except Exception as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    calculator()