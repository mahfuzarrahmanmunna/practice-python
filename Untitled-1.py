def print_pattern(n):
    # Print the first line
    for i in range(n):
        print(" ", end="")
    print("1")

    # Print the middle lines
    for i in range(2, n+1):
        for j in range(n-i+1):
            print(" ", end="")
        print(i, end="")
        for k in range(2*i-3):
            print(" ", end="")
        print(i)

    # Print the last line
    if n != 1:
        for i in range(2*n-1):
            print(i+1, end="")
        print()

if __name__ == "__main__":
    n = int(input().strip())
    print_pattern(n)
