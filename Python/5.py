a = input("enter a word:")
b="aeiou"
vo=0
co=0

for char in a:
    if char.isalpha():
        if char in b:
            vo+=1
        else:
            co+=1
print("V",vo)
print("C",co)
