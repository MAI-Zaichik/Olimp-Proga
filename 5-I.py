N, W = map(int, input().split())

items = []
max_v = 0
for _ in range(N):
    w, v = map(int, input().split())
    items.append((w, v))
    max_v += v

dp = [W + 1] * (max_v + 1)
dp[0] = 0

for w, v in items:
    for j in range(max_v, v - 1, -1):
        if dp[j - v] + w < dp[j]:
            dp[j] = dp[j - v] + w

max_value = 0
for j in range(max_v, -1, -1):
    if dp[j] <= W:
        max_value = j
        break

print(max_value)