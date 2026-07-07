n = int(input())
tests = [ [ int(el) for el in input().split(" ")] for _ in range(n) ]

# largest number tells us what square we are bigger than

def process_test(row, col):
    least_sqrt_less = max(row, col) - 1
    least_square_less = least_sqrt_less ** 2
    clockwise = least_square_less % 2 == 1
    
    if clockwise:
        return least_square_less + row + (least_sqrt_less - col + 1)
    else:
        return least_square_less + col + (least_sqrt_less - row + 1)


for test in tests:
    print(process_test(test[0], test[1]))
