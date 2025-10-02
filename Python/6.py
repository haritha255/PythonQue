# num = int(input("enter a number:"))
# fact=1
# if num<0:
#     print("negative does not have a factorial")
# elif num==0:
#     print("it is 1")
# else:
#     for i in range(1,num + 1):
#         fact*=i
#     print(fact)

def fact(n):
    if n==1 or n==0:
        return 1
    else:
        return n*fact(n-1)
num=int(input("enter a number"))
if num<0:
    print("Does not exist for negative number")
else:
    print(f"factorial of number is {fact(num)}")