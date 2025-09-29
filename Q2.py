s=str(input("Enter the Series you want (sine/cosine/expo) : "))
n = int(input("Enter the number of terms: "))
if(s=="sine"):
    for a in range(0,n):
        exp = 2*a+1
        sign = "-"
        if a%2==0:
            sign="+"
        if a == 0:
            print(f"(x^{exp}/{exp}!)",end=" ")
        else:
            print(f"{sign}(x^{exp}/{exp}!)",end=" ")
if(s=="cosine"):
    for a in range(0,n):
        exp = 2*a
        sign = "-"
        if a%2==0:
            sign="+"
        if a == 0:
            print(f"{1}",end=" ")
        else:
            print(f"{sign}(x^{exp}/{exp}!)",end=" ")
if(s=="expo"):
    for a in range(0,n):
        if a==0:
            print(f"{1}",end="")
        else:
            print(f"+(x^{a}/{a}!)",end=" ")