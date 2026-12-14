def add(number1, number2):
    return  number1 + number2

def subtract(number1, number2):
    return number1 - number2

def multiply(number1, number2):
    return number1 * number2

def divide(number1, number2):
    if number2 ==0:
      return "Error: Cannot divide by zer0"
    else:
      return number1 / number2 

try:
    number1 = float(input("Enter first number: "))
    number2 = float(input("Enter second number: "))
    operation = input("Enter operation (+, -, *, /): ")

    if operation == "+":
        print(add(number1, number2))
    elif operation == "-":
        print(subtract(number1, number2))
    elif operation == "*":
        print(multiply(number1, number2))
    elif operation == "/":
        print(divide(number1, number2))
    else:
        print("Invalid operation")

except ValueError:
    print("Please enter valid numbers")