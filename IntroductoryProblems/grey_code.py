# suppose we have a code for n - 1 do it twice, reverse the second half, put 1 on the first bit and 0 on the second

n = int(input())

def grey_code(n):
    if n <= 0:
        return [""]

    last_case = grey_code(n-1)
    new_case = [ "1" + el for el in last_case ] + [ "0" + el for el in reversed(last_case) ]

    return new_case

for el in grey_code(n):
    print(el)
