n = int(input())

MOD = 10 ** 9 + 7

out = 1

for _ in range(n):
    out = (out * 2) % MOD

print(out)
