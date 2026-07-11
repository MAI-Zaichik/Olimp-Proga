n = int(input())
c = [list(map(int, input().split())) for _ in range(n)]

dp = [[0] * n for _ in range(1 << n)]


for i in range(n):
    dp[1 << i][i] = 1

for mask in range(1 << n):
    for i in range(n):
        if not (mask & (1 << i)) or dp[mask][i] == 0:
            continue
        for j in range(n):
            if mask & (1 << j):
                continue
            if c[i][j] == 1:
                new_mask = mask | (1 << j)
                dp[new_mask][j] += dp[mask][i]

full_mask = (1 << n) - 1
ans = sum(dp[full_mask][i] for i in range(n))
print(ans)