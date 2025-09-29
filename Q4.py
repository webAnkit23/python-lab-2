def print_pascals_triangle(n):
    for i in range (n):
    #print leading spaces
        print(" "*(n-i-1),end=" ")

    #print numbers
    num =1
    for j in range(i+1):
        print(num,end=" ")
        num = num*(i-j)//(j+1)

    print()

rows = int(input("Enter the no. of rows:"))
print_pascals_triangle(rows)
    
