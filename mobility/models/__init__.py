r = 1
n = 3

for i in range(n, 0, -1):
    tmp = i
    for j in range(i, 0, -1):
        tmp += tmp
    
    r = max(r, tmp)
    
print(r)