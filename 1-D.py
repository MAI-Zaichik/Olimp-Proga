def simple_nums(limit):
    is_simple = [True] * (limit + 1)
    simples = []
    for i in range(2, limit + 1):
        if is_simple[i]:
            simples.append(i)
            for j in range(i * i, limit + 1, i):
                is_simple[j] = False
    return simples

simples = simple_nums(110000)

t = int(input())
for _ in range(t):
    n = int(input())

    a = [simples[0]]
    for i in range(1, n):
        a.append(simples[i - 1] * simples[i])

    print(*a)