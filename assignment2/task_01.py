a=int(input("Enter the first number: "))
b=int(input("Enter the second:"))
c=input("Enter the operator: ")

print(a,c,b)

if (c== "+"):
   print("the value=",a+b)
elif (c== "-"):
    print("the value=",a-b)
elif (c== "*"):
    print("the value=",a*b)
elif (c== "%"):
    print("the value=",a%b)
elif (c== "**"):
    print("the value=",a**b)
elif (c== "//"):
    print("the value=",a//b)
elif (c== "/"):
    print("the value=",a/b)
else :
    print("invalid")