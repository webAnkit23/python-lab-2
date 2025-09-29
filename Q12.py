def inverted_full_pyramid(n):
    for i in range(n):
        #print leading spaces
        for j in range(i):
            print(" ",end=' ')
        #print stars
        for k in range(2*(n-i)-1):
            print("*",end=" ")

        print()

rows = int(input("Enter the no. of rows:"))
inverted_full_pyramid(rows)
        
            
