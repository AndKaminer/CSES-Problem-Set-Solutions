s = input()

max_repetition = 0
cur_repetition = 0
cur_char = ""

for char in s:
    if char == cur_char:
        cur_repetition += 1
    else:
        cur_repetition = 1
        cur_char = char

    max_repetition = max(max_repetition, cur_repetition)

print(max_repetition)
