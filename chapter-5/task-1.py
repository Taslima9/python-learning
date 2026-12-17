def calculate(*args, operation="add"):
    if operation not in ("add", "subtract", "multiply", "divide"):
        raise ValueError("Unsupported operation")

    if not args:
        raise ValueError("Provide at least one number")

    result = args[0]

    if operation == "add":
        result = 0
        for number in args:
            result += number
    elif operation == "subtract":
        for number in args[1:]:
            result -= number
    elif operation == "multiply":
        for number in args[1:]:
            result *= number
    else:
        for number in args[1:]:
            if number == 0:
                raise ZeroDivisionError("Cannot divide by zero")
            result /= number

    return result


print(calculate(3, 4, 5))
print(calculate(20, 3, 2, operation="subtract"))
print(calculate(2, 3, 4, operation="multiply"))
print(calculate(100, 5, 2, operation="divide"))