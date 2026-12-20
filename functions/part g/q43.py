#G1
def calculator(a, b, op):
    if op == "+":
        return a + b

    elif op == "-":
        return a - b

    elif op == "*":
        return a * b

    elif op == "/":
        if b == 0:
            return "Cannot divide by zero"

        return a / b

    else:
        return "Unknown operation"


print(calculator(10, 5, "+"))
print(calculator(10, 5, "/"))
print(calculator(10, 0, "/"))
print(calculator(10, 5, "%"))
