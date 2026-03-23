def natural_numbers(n):
    print("natural_numbers series:")
    for i in range(1, n + 1):
        print(i, end=' ')
    print()
def even_numbers(n):
    print("even_numbers series:")
    for i in range(2, n + 1, 2):
        print(i, end=' ')
    print()
def odd_numbers(n):
    print("odd_numbers series:")
    for i in range(1, n + 1, 2):
        print(i, end=' ')
    print()
def fibonacci_numbers(n):
    print("fibonacci_numbers series:")
    a, b = 0, 1
    while a <= n:
        print(a, end=' ')
        a, b = b, a + b
    print()
print("natural_numbers():")

print("even_numbers():")

print("odd_numbers():")

print("fibonacci_numbers():")

choice = input("Enter the series you want to see (natural, even, odd, fibonacci): ")
if choice == "natural":
    natural_numbers()
elif choice == "even":
    even_numbers()
elif choice == "odd":
    odd_numbers()
elif choice == "fibonacci":
    fibonacci_numbers()