# Simple Calculator
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b

while True:
    print("\n1-Add 2-Subtract 3-Multiply 4-Divide 5-Exit")
    choice = input("Enter your choice: ")

    if choice == "5":
        print("Goodbye!")
        break
    if choice not in ["1", "2", "3", "4"]:
        print("Invalid choice")
        continue

    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    if choice == "1":
        print("Result:", add(a, b))
    elif choice == "2":
        print("Result:", subtract(a, b))
    elif choice == "3":
        print("Result:", multiply(a, b))
    else:
        print("Result:", divide(a, b))