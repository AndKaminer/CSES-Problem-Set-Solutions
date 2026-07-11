n = int(input())

# 0s are formed by 2x5s and 10s
# there are definitely more 2s than 5s, so we only need to count 5s

div = 5
count = 0

while div <= n:
    count += n // div
    div *= 5

print(count)
