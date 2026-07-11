n = int(input())
nums_s = input()
nums = [ int(el) for el in nums_s.split(" ") ]
num_sum = sum(nums)

group_sum = 0
min_seen = float('inf')

def recurse(i):
    global min_seen, group_sum
    if i == n:
        diff = abs(num_sum - 2 * group_sum)
        min_seen = min(min_seen, diff)
        return

    group_sum += nums[i]
    recurse(i+1)
    group_sum -= nums[i]

    recurse(i+1)

recurse(0)
print(min_seen)
