import mymath

while True:
    print("\n1-Factorial 2-Prime 3-Reverse 4-Exit")
    choice = input("Enter your choice: ")

    if choice == "4":
        break
    if choice not in ("1", "2", "3"):
        print("Invalid choice")
        continue

    text = input("Enter a positive whole number: ")
    if not text.isdecimal():
        print("Invalid number")
        continue
    n = int(text)

    if choice == "1":
        print("Factorial:", mymath.factorial(n))
    elif choice == "2":
        print("Prime" if mymath.is_prime(n) else "Not prime")
    else:
        print("Reversed:", mymath.reverse_number(n))