t = int(input())
pairs = [ (int(a) for a in input().split(" ")) for _ in range(t) ]

# we need:
# a = 2x + y
# b = 2y + x

# 2a = 4x + 2y
# -> 2a - b = 3x

# 2b = 4y + 2x
# 2b - a = 3y

# need to check x and y positive and divisible by 3

# does this work? ju

def check(a, b):
    return (2 * a - b) % 3 == 0 and 2 * a - b >= 0 and 2 * b - a >= 0

for a, b in pairs:
    if check(a, b):
        print("YES")
    else:
        print("NO")
