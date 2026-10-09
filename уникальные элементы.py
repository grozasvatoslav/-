a = list(map(int, input().split()))
max_count = 0
result = a
for x in a:
    cnt = 0
    for y in a:
        if x ==y:
            cnt += 1
        if cnt > max_count:
            max_count = cnt
            result = x
print(result)
        
