sum_even = 0
sum_odd = 0

while True:
    num = int(input("pls enter a number: "))

    if num == 0:
        break

    if num % 2 == 0:
        sum_even += num
    else:
        sum_odd += num

print("sum of even :", sum_even)
print("sum of odd:", sum_odd)