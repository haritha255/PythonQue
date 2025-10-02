num = int(input("enter a number"))
a,b=0,1
count=0
if num<=0:
    print("enter a +ve number")
elif num==1:
    print("fibbinoci",a)
else:
    print("fibinoci series",end=" ")
    while count<num:
        print(a,end=" ")
        a,b=b,a+b
        count+=1