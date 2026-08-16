def print_digits(n):
    while n > 0:
        digit = n % 10
        print(digit)
        n = n //10

n = int(input("Enter a number: "))
print_digits(n)
