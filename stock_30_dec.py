a = [7, 1, 5, 3, 6, 4]
max_profit = 0
left = 0
for i in range(1,len(a)):
    if a[i] < a[left]:
        left = i
    else:
        if max_profit < a[i]- a[left]:
            max_profit = a[i] - a[left]   
print(max_profit)
