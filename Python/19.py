num = [1, 2, 3, 4, 6, 7, 8, 9, 10]

n = len(num) + 1

total_sum = n * (n + 1) // 2
list_sum = sum(num)

missing = total_sum - list_sum

print("List:", num)
print("Missing number:", missing)