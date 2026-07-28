count = 0
sum_num = 0
for i in range(100, 1000, 2):
    count = count + 1
    sum_num = sum_num + i
print(sum_num)
avg= sum_num / count
print("avg: ", avg)