# Pattern Printing in Python

def pyramid_pattern(n):
    for i in range(1, n+1):
        print(" " * (n-i) + "*" * (2*i-1))

def right_triangle(n):
    for i in range(1, n+1):
        print("*" * i)

def inverted_triangle(n):
    for i in range(n, 0, -1):
        print("*" * i)

def diamond_pattern(n):
    # upper pyramid
    for i in range(1, n+1):
        print(" " * (n-i) + "*" * (2*i-1))
    # lower pyramid
    for i in range(n-1, 0, -1):
        print(" " * (n-i) + "*" * (2*i-1))

# Driver code
rows = 5
print("Pyramid Pattern:")
pyramid_pattern(rows)

print("\nRight Triangle:")
right_triangle(rows)

print("\nInverted Triangle:")
inverted_triangle(rows)

print("\nDiamond Pattern:")
diamond_pattern(rows)
