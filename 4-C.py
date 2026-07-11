t = int(input())
for _ in range(t):
    n, m, k = map(int, input().split())

    ans = []
    for x in range(n, k - 1, -1):
        ans.append(x)
    for x in range(k - 1, m, -1):
        ans.append(x)
    for x in range(1, m + 1):
        ans.append(x)

    print(*ans)