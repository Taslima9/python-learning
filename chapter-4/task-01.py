def check_number(value):
    return value.isdigit()

def table(number, max_value):
    for i in range(1, max_value  + 1):
        print(f"{number} x {i} = {number * i}")

number = input("Enter a numner: ")
max_value = input("Enter maximum value: ")

if check_number(number) and check_number(max_value):
    table(int(number), int(max_value))
else:
    print("please enter valid number")
        