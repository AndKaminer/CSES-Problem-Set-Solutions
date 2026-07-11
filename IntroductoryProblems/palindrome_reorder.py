import sys
import collections

s = input()

counts = collections.Counter(s)

num_odds = sum([ 1 if val % 2 == 1 else 0 for val in counts.values() ])

if num_odds > 1:
    print("NO SOLUTION")
    sys.exit()

out = ""

for char in counts:
    out += char * (counts[char] // 2)

if num_odds == 0:
    print(out + out[::-1])
else:
    odd_char = [val for val in counts if counts[val] % 2 == 1][0]
    print(out + odd_char + out[::-1])
