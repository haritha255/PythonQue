a = int(input("enter a number"))
b = int(input("enter a number"))
c = int(input("enter a number"))

if a>=b and a>=c:
    print(f"{a} is the greatest")
elif b>=c and b>=a:
    print(f"{b} is the greatest")
else:
    print(f"{c} is the greatest")

