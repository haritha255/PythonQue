a=input("enter a string:")
b=""

for char in a:
    b=char+b
print(b)
if a==b:
    print("palindrome")
else:
    print("not palindrome")
