import math

rows = int(input("Enter number of rows: "))
for n in range(rows):
    for s in range(rows - n - 1):
        print(" ", end="")
    for k in range(n + 1):
        val = math.factorial(n) // (math.factorial(k) * math.factorial(n - k))
        print(val, end=" ")
    print()
