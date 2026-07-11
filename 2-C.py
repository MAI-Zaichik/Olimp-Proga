s = input().strip()
rev_s = s[::-1]
combined = s + '#' + rev_s

n = len(combined)
pi = [0] * n

for i in range(1, n):
    j = pi[i - 1]
    while j > 0 and combined[i] != combined[j]:
        j = pi[j - 1]
    if combined[i] == combined[j]:
        j += 1
    pi[i] = j

print(pi[-1])