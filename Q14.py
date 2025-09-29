a = int(input("Enter the first term:"))
d = int(input("Enter the commen difference:"))
n = int(input("Enter the number of term:"))

print("AP series:")
for i in range(n):
    term = a+i*d
    print(term,end=" ")
