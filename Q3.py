def print_full_pyramid(n):
    for i in range(1 , n+1):
        #print leading spaces
        for j in range(n-i):
            print(" ",end=" ")

        for j in range(2*i-1):
            print("*",end=" ")

        print()

rows = int(input("Enter the mumber of rows:"))
print_full_pyramid(rows)

            
