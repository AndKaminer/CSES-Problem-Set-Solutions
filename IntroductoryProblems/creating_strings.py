import collections

s = input()

counter = collections.Counter(s)

out = []
cur = ""

def backtrack(i):
    global cur
    if i == len(s):
        out.append(cur)
        return
    for char in sorted(counter):
        if counter[char] > 0:
            cur += char
            counter[char] -= 1
            backtrack(i+1)
            counter[char] += 1
            cur = cur[:-1]

backtrack(0)
print(len(out))
for string in out:
    print(string)
