import sys

n = int(input())

# n = 1 -> NO
# n = 2 -> NO
# n = 3 -> YES 1,2  3
# n = 4 -> YES 1,4  2,3
# n = 5 -> NO (termial of 5 is 27 odd)
# n = 6 -> 1 2 3 4 5 6 (termial of 6 is 21 odd)
# n = 7 -> YES 1,2,4,7  3,5,6

# how do we construct this? 
# start at sum / 2
# greedily subtract the largest that doesn't break

termial = (n * (n + 1)) // 2
if termial % 2 == 1:
    print("NO")
    sys.exit()
else:
    print("YES")

half_tern = termial // 2
available_numbers = [ i for i in range(1, n + 1) ]
part_1 = []
p1_sum = half_tern
part_2 = []
while available_numbers:
    while available_numbers and available_numbers[-1] > p1_sum:
        part_2.append(available_numbers[-1])
        available_numbers.pop()

    if available_numbers:
        part_1.append(available_numbers[-1])
        p1_sum -= available_numbers[-1]
        available_numbers.pop()

print(len(part_1))
for el in part_1:
    print(el, end=" ")
print("")

print(len(part_2))
for el in part_2:
    print(el, end=" ")
