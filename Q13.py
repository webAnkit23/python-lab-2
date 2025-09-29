def print_hollow_square(n):
    for i in range(n):
        if i == 0 or i == n - 1:
            print('*' * n)
        else:
            print('*' + ' ' * (n - 2) + '*')

# Example usage
size =int(input("enter no. of rows:"))
print_hollow_square(size)
