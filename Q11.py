def inverted_left_half_pyramid(n):
    for i in range(n,0,-1):
        print(' '*(n-i)+'*'*i)

rows = int(input("Enter the no. of rows:"))
inverted_left_half_pyramid(rows)
