n = int(input())
tot = sum([ int(el) for el in input().split(" ") ])

for num in range(1, n+1):
    tot -= num

print(-tot)
