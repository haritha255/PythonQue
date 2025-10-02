numbers = [10, 20, 4, 45, 99, 99]

uni_num=list(set(numbers))
uni_num.sort()

if len(uni_num):
    print("Second largest number is:", uni_num[-2])