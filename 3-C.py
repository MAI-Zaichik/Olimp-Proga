MOD = 10**9 + 7

n, m, k = map(int, input().split())
danger = [set() for _ in range(n + 1)]
for _ in range(k):
    x, y = map(int, input().split())
    danger[x].add(y)

dp = [0] * (m + 1)
dp[0] = 1

for i in range(n + 1):
    for j in range(m + 1):
        if j in danger[i]:
            dp[j] = 0
        else:
            if i == 0 and j == 0:
                continue
            if j > 0:
                dp[j] = (dp[j] + dp[j-1]) % MOD

print(dp[m])