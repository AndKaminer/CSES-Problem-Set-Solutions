n = int(input())

# n = 1
# 1 3

# n = 2
# 1 2
# 1 3
# 2 3

# n = 3
# 1 3
# 1 2
# 3 2
# 1 3
# 2 1
# 2 3
# 1 3

# most efficient is to get the bottom to 3 and have everything left in a tower on one of the other two
# how do we go from 1..n 0 0 to 1..n-1 0 n ?
# first we need to get n out from the bottom
# we need to construct 1..n-1 in another column
# given: we have 2 free spaces
# 1 2..n 0
# 1 3..n 2
# 0 3..n 1..2
# 3 4..n 1..2

# 
def move_tower(n, start, end):
    if n == 1:
        print(start, end, sep=" ")
        return 1

    middle = [el for el in range(1, 4) if el != start and el != end][0]

    n_minus_one = move_tower(n-1, start, middle)
    print(start, end)
    move_tower(n-1, middle, end)

    return 2 * n_minus_one + 1


cur = 1
for _ in range(n-1):
    cur *= 2
    cur += 1

print(cur)
move_tower(n, 1, 3)
