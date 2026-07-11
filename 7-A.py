t = int(input())
for _ in range(t):
    lt = list(map(int, input().split()))
    k, a, b = lt[0], lt[1], lt[2]
    if 2 * a > b:
        if k % 2 == 0 : print(int(b * k / 2))
        else :  print(int((b * (k - 1)) / 2 + a))
    else:
        print(a * k)
