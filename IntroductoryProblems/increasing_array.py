n = int(input())
x = [ int(el) for el in input().split(" ") ]

moves = 0
for i, x_i in enumerate(x):
    if i == 0:
        continue
    
    if x_i >= x[i-1]:
        continue

    moves += x[i-1] - x_i
    x[i] = x[i-1]
print(moves)
