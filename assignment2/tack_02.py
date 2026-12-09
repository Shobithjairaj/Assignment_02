a=int(input("Enter the number: "))
for i in range(1, a+1):
        for b in range(i,0,-1):
            if b>1:
                print(b,end="")
            else:
                print(b)