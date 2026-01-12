a=int(input("enter the first number"))
b=int(input("enter the second number"))
print("press 1 for addition")
print("press 2 for subtraction")
print("press 3 for multiplication")
print("press 4 for division")
c=int(input("enter the choice:"))
if c==1:
    print("addition:",a+b)
elif c==2:
    print("subtraction:",a-b)
elif c==3:
    print("multiplication:",a*b)
elif c==4:
    print("division:",a/b)
else:
    print("invalid operation")
