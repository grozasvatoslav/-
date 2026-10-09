n = int(input())
a = list(map(int, input().split()))
mid_pos = n // 2
for x in a:
    less =0
    for y in a:
        if y < x:
            less += 1
    if less == mid_pos:
        print(x)
        break
            
