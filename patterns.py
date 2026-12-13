# Q2: Multiplication tables from 1 to 10 as a grid, using nested loops

print("Multiplication Tables (1 to 10)\n")

# Header row
print("    |", end="")
for col in range(1, 11):
    print(f"{col:4}", end="")
print()
print("----+" + "-" * 40)

# Outer loop picks the row, inner loop fills the columns
for row in range(1, 11):
    print(f"{row:3} |", end="")
    for col in range(1, 11):
        print(f"{row * col:4}", end="")
    print()